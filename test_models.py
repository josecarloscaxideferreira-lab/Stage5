"""
Tests for models.py (development verification & readiness pipeline).

STATUS: written WITHOUT being executed. No pass count is claimed. Run
    pytest -v test_models.py
and keep the raw output. Treat every failure as information about either the
models or these tests; do not edit expectations to make them pass without a
recorded reason.

Conventions
-----------
* Plain tests assert the behaviour the models are *intended* to have.
* ``xfail`` tests document known gaps found in review. They are expected to
  fail today. When a gap is fixed, the XPASS tells you to remove the marker.
* Tests whose expected outcome depends on Pydantic internals I could not
  confirm are collected in ``TestLessCertainExpectations``. If one fails, check
  the Pydantic version first.
* Known-answer tests against real records are skipped unless the environment
  variables below are set. They only READ files, and they refuse any path that
  looks held-out.

      STAGE5_CANONICAL_RECORDS   path to canonical development records
      STAGE5_CHECKPOINT10_RECORDS path to the checkpoint-10 submission

  Each path may be a directory of ``*.json`` files (one record per file) or a
  single JSON file containing a list of records. That layout is an ASSUMPTION;
  adapt the loader if the real files differ.
"""

import copy
import json
import math
import os
from pathlib import Path

import pytest

from models import (
    GATE_FIELD_NAMES,
    ClassListEntry,
    Criterion,
    EligibleEntry,
    EligiblePopulation,
    ExcludedEntry,
    PopulationRules,
    ReadinessGate,
    VerificationRecord,
    normalize_is_real,
    normalize_parity,
    parse_optional_number,
)

# ---------------------------------------------------------------------------
# Builders
# ---------------------------------------------------------------------------

NONFINITE_STRINGS = ["nan", "NaN", "inf", "-inf", "+inf", "Infinity", "-infinity", "  nan  "]

NUMERIC_FIELDS_SAMPLE = [
    "lowest_zero", "H_eff", "count_chi", "count_conj", "included_chi",
    "residual_conj", "max_phase_chi", "step_conj", "elapsed_s",
    "predictor_zeros_chi", "zeros_le_0p1_chi",
]


def good_record(**over):
    rec = {
        "class_key": "5:even:real",
        "status": "VERIFIED",
        "conductor": 5,
        "parity": "even",
        "is_real": True,
        "lowest_zero": 1.5,
        "H_eff": 150.0,
        "count_chi": 5, "count_conj": 5,
        "included_chi": 5, "included_conj": 5,
        "zeros_le_0p1_chi": 0, "zeros_le_0p1_conj": 0,
        "residual_chi": 0.0, "residual_conj": 0.0,
        "max_phase_chi": 0.1, "max_phase_conj": 0.1,
        "step_chi": 0.01, "step_conj": 0.01,
    }
    rec.update(over)
    return rec


def good_gate(**over):
    gate = {
        "schema": "readiness-gate-v1",
        "frozen": True,
        "criteria": {"lowest_zero": {"min": 0.1}, "H_eff": {"min": 100}},
        "population": {
            "min_eligible": 198,
            "require_all_conductors": True,
            "require_real_and_nonreal": True,
        },
    }
    gate.update(over)
    return gate


SHA_OK = "a" * 64


def entry(position, key, **over):
    e = {"position": position, "class_key": key, "conductor": 5,
         "parity": "even", "is_real": True}
    e.update(over)
    return e


def good_population(n_eligible=2, n_excluded=1, **over):
    eligible = [entry(i + 1, f"k{i + 1}") for i in range(n_eligible)]
    excluded = [entry(100 + i, f"x{i + 1}", reason="lowest zero <= 0.1")
                for i in range(n_excluded)]
    pop = {
        "schema": "eligible-population-v2",
        "inputs": {"gate_sha256": SHA_OK},
        "counts": {"eligible": n_eligible, "excluded": n_excluded},
        "population_level_failures": [],
        "population_ready": True,
        "eligible": eligible,
        "excluded": excluded,
        "population_sha256": SHA_OK,
    }
    pop.update(over)
    return pop


# ---------------------------------------------------------------------------
# parse_optional_number
# ---------------------------------------------------------------------------

class TestParseOptionalNumber:
    @pytest.mark.parametrize("v", [None, "", "  ", "none", "None", "null"])
    def test_empty_forms_become_none(self, v):
        assert parse_optional_number(v) is None

    @pytest.mark.parametrize("v,expected", [("12", 12), ("-3", -3), ("1.5", 1.5), ("1e3", 1000.0)])
    def test_numeric_strings(self, v, expected):
        out = parse_optional_number(v)
        assert out == expected
        assert not isinstance(out, bool)

    @pytest.mark.parametrize("v", NONFINITE_STRINGS)
    def test_nonfinite_strings_rejected(self, v):
        with pytest.raises(ValueError):
            parse_optional_number(v)

    @pytest.mark.parametrize("v", [float("nan"), float("inf"), float("-inf")])
    def test_nonfinite_floats_rejected(self, v):
        with pytest.raises(ValueError):
            parse_optional_number(v)

    @pytest.mark.parametrize("v", [True, False])
    def test_bool_rejected(self, v):
        with pytest.raises(ValueError):
            parse_optional_number(v)

    @pytest.mark.parametrize("v", ["abc", "1.2.3", "0x10", "1e400", "--1", [1], {"a": 1}])
    def test_garbage_rejected(self, v):
        with pytest.raises(ValueError):
            parse_optional_number(v)

    def test_python_numbers_pass_through(self):
        assert parse_optional_number(7) == 7
        assert parse_optional_number(0.25) == 0.25

    @pytest.mark.xfail(reason="GAP: int('1_000') accepts underscores; decide whether to reject")
    def test_underscore_separators_rejected(self):
        with pytest.raises(ValueError):
            parse_optional_number("1_000")


# ---------------------------------------------------------------------------
# normalisers
# ---------------------------------------------------------------------------

class TestNormalisers:
    @pytest.mark.parametrize("v,out", [(1, "odd"), (0, "even"), ("1", "odd"), ("0", "even"),
                                       ("Odd", "odd"), (" EVEN ", "even")])
    def test_parity_ok(self, v, out):
        assert normalize_parity(v) == out

    @pytest.mark.parametrize("v", [True, False, 2, -1, "maybe", "", None, 1.0, [1]])
    def test_parity_rejected(self, v):
        with pytest.raises(ValueError):
            normalize_parity(v)

    @pytest.mark.parametrize("v,out", [(True, True), (False, False), ("true", True),
                                       ("False", False), ("1", True), ("0", False),
                                       ("yes", True), ("no", False), (1, True), (0, False)])
    def test_is_real_ok(self, v, out):
        assert normalize_is_real(v) is out

    @pytest.mark.parametrize("v", [2, -1, "maybe", "", None, float("nan"), [True]])
    def test_is_real_rejected(self, v):
        with pytest.raises(ValueError):
            normalize_is_real(v)


# ---------------------------------------------------------------------------
# Criterion / gate
# ---------------------------------------------------------------------------

class TestCriterion:
    def test_min_only(self):
        assert Criterion(min=0.1).min == 0.1

    def test_max_only(self):
        assert Criterion(max=3.0).max == 3.0

    def test_min_equals_max_ok(self):
        Criterion(min=2.0, max=2.0)

    def test_empty_rejected(self):
        with pytest.raises(ValueError):
            Criterion()

    def test_min_greater_than_max_rejected(self):
        with pytest.raises(ValueError):
            Criterion(min=3.0, max=1.0)

    @pytest.mark.parametrize("bad", [float("nan"), float("inf"), float("-inf")])
    @pytest.mark.parametrize("side", ["min", "max"])
    def test_nonfinite_bounds_rejected(self, side, bad):
        with pytest.raises(ValueError):
            Criterion(**{side: bad})

    def test_extra_field_rejected(self):
        with pytest.raises(ValueError):
            Criterion(min=1.0, mean=2.0)


class TestPopulationRules:
    def test_happy(self):
        PopulationRules(min_eligible=198, require_all_conductors=True,
                        require_real_and_nonreal=True)

    def test_negative_min_rejected(self):
        with pytest.raises(ValueError):
            PopulationRules(min_eligible=-1, require_all_conductors=True,
                            require_real_and_nonreal=True)

    def test_string_number_rejected_under_strict(self):
        with pytest.raises(ValueError):
            PopulationRules(min_eligible="198", require_all_conductors=True,
                            require_real_and_nonreal=True)


class TestReadinessGate:
    def test_happy(self):
        g = ReadinessGate.model_validate(good_gate())
        assert g.frozen is True
        assert set(g.criteria) <= GATE_FIELD_NAMES

    def test_not_frozen_rejected(self):
        with pytest.raises(ValueError):
            ReadinessGate.model_validate(good_gate(frozen=False))

    def test_empty_criteria_rejected(self):
        with pytest.raises(ValueError):
            ReadinessGate.model_validate(good_gate(criteria={}))

    def test_empty_criteria_allowed_only_when_flagged(self):
        g = ReadinessGate.model_validate(good_gate(criteria={}, allow_empty_criteria=True))
        assert g.criteria == {}

    def test_unknown_criteria_field_rejected(self):
        with pytest.raises(ValueError):
            ReadinessGate.model_validate(good_gate(criteria={"made_up": {"min": 1}}))

    def test_wrong_schema_rejected(self):
        with pytest.raises(ValueError):
            ReadinessGate.model_validate(good_gate(schema="readiness-gate-v2"))

    def test_missing_schema_rejected(self):
        g = good_gate()
        del g["schema"]
        with pytest.raises(ValueError):
            ReadinessGate.model_validate(g)

    def test_extra_top_level_field_rejected(self):
        with pytest.raises(ValueError):
            ReadinessGate.model_validate(good_gate(notes="hi"))

    def test_populate_by_field_name(self):
        g = good_gate()
        g["schema_"] = g.pop("schema")
        ReadinessGate.model_validate(g)

    def test_every_allowed_field_name_usable(self):
        crit = {name: {"min": 0} for name in GATE_FIELD_NAMES}
        ReadinessGate.model_validate(good_gate(criteria=crit))

    def test_json_round_trip(self):
        g = ReadinessGate.model_validate(good_gate())
        text = g.model_dump_json(by_alias=True)
        again = ReadinessGate.model_validate_json(text)
        assert again == g


# ---------------------------------------------------------------------------
# VerificationRecord
# ---------------------------------------------------------------------------

class TestVerificationRecord:
    def test_verified_happy(self):
        r = VerificationRecord.model_validate(good_record())
        assert r.status == "VERIFIED"
        assert r.parity == "even" and r.is_real is True

    @pytest.mark.parametrize("missing", ["lowest_zero", "H_eff"])
    def test_verified_requires_core_fields(self, missing):
        rec = good_record()
        del rec[missing]
        with pytest.raises(ValueError):
            VerificationRecord.model_validate(rec)

    @pytest.mark.parametrize("missing", ["lowest_zero", "H_eff"])
    def test_verified_core_field_empty_cell_rejected(self, missing):
        with pytest.raises(ValueError):
            VerificationRecord.model_validate(good_record(**{missing: ""}))

    def test_not_verified_happy(self):
        rec = {"class_key": "k", "status": "NOT VERIFIED", "reason": "lowest zero <= 0.1"}
        assert VerificationRecord.model_validate(rec).status == "NOT VERIFIED"

    @pytest.mark.parametrize("reason", [None, "", "   "])
    def test_not_verified_requires_reason(self, reason):
        with pytest.raises(ValueError):
            VerificationRecord.model_validate(
                {"class_key": "k", "status": "NOT VERIFIED", "reason": reason})

    def test_not_verified_without_reason_key_rejected(self):
        with pytest.raises(ValueError):
            VerificationRecord.model_validate({"class_key": "k", "status": "NOT VERIFIED"})

    def test_bad_status_rejected(self):
        with pytest.raises(ValueError):
            VerificationRecord.model_validate(good_record(status="verified"))

    @pytest.mark.parametrize("field", NUMERIC_FIELDS_SAMPLE)
    @pytest.mark.parametrize("bad", NONFINITE_STRINGS)
    def test_nonfinite_strings_rejected_in_fields(self, field, bad):
        with pytest.raises(ValueError):
            VerificationRecord.model_validate(good_record(**{field: bad}))

    @pytest.mark.parametrize("field", NUMERIC_FIELDS_SAMPLE)
    @pytest.mark.parametrize("bad", [float("nan"), float("inf"), float("-inf")])
    def test_nonfinite_floats_rejected_in_fields(self, field, bad):
        with pytest.raises(ValueError):
            VerificationRecord.model_validate(good_record(**{field: bad}))

    @pytest.mark.parametrize("field", ["count_chi", "lowest_zero", "step_conj", "conductor"])
    @pytest.mark.parametrize("bad", [True, False])
    def test_bool_rejected_where_number_expected(self, field, bad):
        with pytest.raises(ValueError):
            VerificationRecord.model_validate(good_record(**{field: bad}))

    def test_empty_cell_becomes_none_for_optional_field(self):
        r = VerificationRecord.model_validate(good_record(residual_chi=""))
        assert r.residual_chi is None

    def test_csv_style_strings(self):
        rec = good_record(count_chi="5", lowest_zero="1.5", H_eff="150", conductor="5",
                          parity="0", is_real="True")
        r = VerificationRecord.model_validate(rec)
        assert r.count_chi == 5 and r.lowest_zero == 1.5 and r.H_eff == 150
        assert r.conductor == 5 and r.parity == "even" and r.is_real is True

    def test_parity_numeric_forms(self):
        assert VerificationRecord.model_validate(good_record(parity=1)).parity == "odd"
        assert VerificationRecord.model_validate(good_record(parity="1")).parity == "odd"

    @pytest.mark.parametrize("bad", [True, 2, "maybe"])
    def test_bad_parity_rejected(self, bad):
        with pytest.raises(ValueError):
            VerificationRecord.model_validate(good_record(parity=bad))

    @pytest.mark.parametrize("bad", ["maybe", 2, [True]])
    def test_bad_is_real_rejected(self, bad):
        with pytest.raises(ValueError):
            VerificationRecord.model_validate(good_record(is_real=bad))

    def test_unknown_extra_field_rejected(self):
        with pytest.raises(ValueError):
            VerificationRecord.model_validate(good_record(surprise=1))

    def test_known_diagnostic_collected(self):
        r = VerificationRecord.model_validate(good_record(attempts_chi=3))
        assert r.diagnostics.get("attempts_chi") == 3
        assert not hasattr(r, "attempts_chi")

    def test_zero_lists_accepted(self):
        r = VerificationRecord.model_validate(
            good_record(zeros_chi=[1.5, 2.5], zeros_conj=[1.5, 2.5], elapsed_s=0.2))
        assert r.zeros_chi == [1.5, 2.5]

    @pytest.mark.xfail(reason="GAP: list items carry no allow_inf_nan=False and the pre-parse "
                              "does not look inside lists, so NaN/inf in zero lists is accepted")
    @pytest.mark.parametrize("bad", [float("nan"), float("inf"), float("-inf")])
    def test_nonfinite_inside_zero_list_rejected(self, bad):
        with pytest.raises(ValueError):
            VerificationRecord.model_validate(good_record(zeros_chi=[1.5, bad]))

    def test_input_dict_not_mutated(self):
        rec = good_record(attempts_chi=3, parity="0")
        snapshot = copy.deepcopy(rec)
        VerificationRecord.model_validate(rec)
        assert rec == snapshot

    def test_included_accessor_prefers_csv_name(self):
        r = VerificationRecord.model_validate(good_record(included_chi=5, predictor_zeros_chi=9))
        assert r.get_included_chi() == 5

    def test_included_accessor_falls_back_to_json_name(self):
        rec = good_record(predictor_zeros_chi=7)
        del rec["included_chi"]
        assert VerificationRecord.model_validate(rec).get_included_chi() == 7

    def test_included_accessor_none_when_absent(self):
        rec = good_record()
        del rec["included_chi"]
        assert VerificationRecord.model_validate(rec).get_included_chi() is None

    # ---- known gaps found in review (expected to fail until fixed) ----

    @pytest.mark.xfail(reason="GAP: caller-supplied diagnostics dict is updated in place")
    def test_caller_diagnostics_dict_not_mutated(self):
        diag = {"note": 1}
        VerificationRecord.model_validate(good_record(diagnostics=diag, attempts_chi=3))
        assert diag == {"note": 1}

    @pytest.mark.xfail(reason="GAP: included_* and predictor_zeros_* may disagree unnoticed")
    def test_disagreeing_alias_fields_rejected(self):
        with pytest.raises(ValueError):
            VerificationRecord.model_validate(
                good_record(included_chi=5, predictor_zeros_chi=9))

    @pytest.mark.xfail(reason="GAP: VERIFIED only requires lowest_zero and H_eff; builder must check the rest")
    @pytest.mark.parametrize("missing", sorted(GATE_FIELD_NAMES - {"lowest_zero", "H_eff"}))
    def test_verified_missing_other_gate_field_rejected(self, missing):
        rec = good_record()
        rec.pop(missing, None)
        with pytest.raises(ValueError):
            VerificationRecord.model_validate(rec)

    @pytest.mark.xfail(reason="GAP: no gate_value() accessor; None could be misread as a pass")
    def test_gate_value_accessor_raises_on_missing(self):
        rec = good_record()
        del rec["residual_chi"]
        r = VerificationRecord.model_validate(rec)
        with pytest.raises(ValueError):
            r.gate_value("residual_chi")

    @pytest.mark.xfail(reason="GAP: no gate_value() accessor handling the included_* alias")
    def test_gate_value_resolves_included_alias(self):
        rec = good_record(predictor_zeros_chi=7)
        del rec["included_chi"]
        assert VerificationRecord.model_validate(rec).gate_value("included_chi") == 7

    @pytest.mark.xfail(reason="GAP: float with an exact integer value (12.0) rejected for int fields")
    def test_conductor_float_with_integer_value(self):
        assert VerificationRecord.model_validate(good_record(conductor="12.0")).conductor == 12


# ---------------------------------------------------------------------------
# ClassListEntry
# ---------------------------------------------------------------------------

class TestClassListEntry:
    def row(self, **over):
        r = {"class_key": "k1", "position": 1, "conductor": 5, "parity": 0, "is_real": True}
        r.update(over)
        return r

    def test_happy_and_normalisation(self):
        e = ClassListEntry.model_validate(self.row(parity="1", is_real="False"))
        assert e.parity == "odd" and e.is_real is False

    @pytest.mark.parametrize("field,bad", [("position", 0), ("position", -1),
                                           ("conductor", 0), ("conductor", -5)])
    def test_range_violations_rejected(self, field, bad):
        with pytest.raises(ValueError):
            ClassListEntry.model_validate(self.row(**{field: bad}))

    def test_extra_field_rejected(self):
        with pytest.raises(ValueError):
            ClassListEntry.model_validate(self.row(note="x"))

    def test_missing_field_rejected(self):
        r = self.row()
        del r["position"]
        with pytest.raises(ValueError):
            ClassListEntry.model_validate(r)

    def test_csv_numeric_strings_currently_rejected(self):
        """Documents CURRENT behaviour: strict ints refuse '31'. If the class list
        can arrive from CSV, change the model and flip this test."""
        with pytest.raises(ValueError):
            ClassListEntry.model_validate(self.row(position="31"))


# ---------------------------------------------------------------------------
# EligiblePopulation
# ---------------------------------------------------------------------------

class TestEligiblePopulation:
    def test_happy(self):
        EligiblePopulation.model_validate(good_population())

    def test_not_ready_with_failures_ok(self):
        EligiblePopulation.model_validate(good_population(
            population_ready=False, population_level_failures=["min_eligible not met"]))

    def test_ready_with_failures_rejected(self):
        with pytest.raises(ValueError):
            EligiblePopulation.model_validate(
                good_population(population_level_failures=["x"]))

    def test_not_ready_without_failures_rejected(self):
        with pytest.raises(ValueError):
            EligiblePopulation.model_validate(good_population(population_ready=False))

    def test_eligible_count_mismatch_rejected(self):
        with pytest.raises(ValueError):
            EligiblePopulation.model_validate(
                good_population(counts={"eligible": 99, "excluded": 1}))

    def test_excluded_count_mismatch_rejected(self):
        with pytest.raises(ValueError):
            EligiblePopulation.model_validate(
                good_population(counts={"eligible": 2, "excluded": 99}))

    def test_missing_count_key_rejected(self):
        with pytest.raises(ValueError):
            EligiblePopulation.model_validate(good_population(counts={"eligible": 2}))

    def test_duplicate_class_key_in_eligible_rejected(self):
        pop = good_population()
        pop["eligible"][1]["class_key"] = pop["eligible"][0]["class_key"]
        with pytest.raises(ValueError):
            EligiblePopulation.model_validate(pop)

    def test_duplicate_class_key_in_excluded_rejected(self):
        pop = good_population(n_excluded=2, counts={"eligible": 2, "excluded": 2})
        pop["excluded"][1]["class_key"] = pop["excluded"][0]["class_key"]
        with pytest.raises(ValueError):
            EligiblePopulation.model_validate(pop)

    def test_class_key_in_both_lists_rejected(self):
        pop = good_population()
        pop["excluded"][0]["class_key"] = pop["eligible"][0]["class_key"]
        with pytest.raises(ValueError):
            EligiblePopulation.model_validate(pop)

    def test_duplicate_position_in_eligible_rejected(self):
        pop = good_population()
        pop["eligible"][1]["position"] = pop["eligible"][0]["position"]
        with pytest.raises(ValueError):
            EligiblePopulation.model_validate(pop)

    @pytest.mark.parametrize("sha", ["a" * 63, "a" * 65, "A" * 64, "g" * 64, "", " " + "a" * 63])
    def test_bad_sha_format_rejected(self, sha):
        with pytest.raises(ValueError):
            EligiblePopulation.model_validate(good_population(population_sha256=sha))

    def test_excluded_requires_reason(self):
        pop = good_population()
        del pop["excluded"][0]["reason"]
        with pytest.raises(ValueError):
            EligiblePopulation.model_validate(pop)

    def test_eligible_entry_does_not_accept_reason(self):
        with pytest.raises(ValueError):
            EligibleEntry.model_validate(entry(1, "k", reason="x"))

    def test_excluded_is_not_an_eligible_instance(self):
        assert not issubclass(ExcludedEntry, EligibleEntry)

    def test_extra_top_level_field_rejected(self):
        with pytest.raises(ValueError):
            EligiblePopulation.model_validate(good_population(note="x"))

    def test_wrong_schema_rejected(self):
        with pytest.raises(ValueError):
            EligiblePopulation.model_validate(good_population(schema="eligible-population-v1"))

    # ---- known gaps found in review ----

    @pytest.mark.xfail(reason="GAP: duplicate positions inside excluded are not checked")
    def test_duplicate_position_in_excluded_rejected(self):
        pop = good_population(n_excluded=2, counts={"eligible": 2, "excluded": 2})
        pop["excluded"][1]["position"] = pop["excluded"][0]["position"]
        with pytest.raises(ValueError):
            EligiblePopulation.model_validate(pop)

    @pytest.mark.xfail(reason="GAP: a position can appear in both eligible and excluded")
    def test_position_in_both_lists_rejected(self):
        pop = good_population()
        pop["excluded"][0]["position"] = pop["eligible"][0]["position"]
        with pytest.raises(ValueError):
            EligiblePopulation.model_validate(pop)

    @pytest.mark.xfail(reason="GAP: empty exclusion reason accepted")
    def test_empty_exclusion_reason_rejected(self):
        pop = good_population()
        pop["excluded"][0]["reason"] = ""
        with pytest.raises(ValueError):
            EligiblePopulation.model_validate(pop)

    @pytest.mark.xfail(reason="GAP: counts is an untyped dict; unexpected keys accepted")
    def test_unexpected_counts_key_rejected(self):
        with pytest.raises(ValueError):
            EligiblePopulation.model_validate(
                good_population(counts={"eligible": 2, "excluded": 1, "bonus": 5}))


# ---------------------------------------------------------------------------
# Expectations I am less sure of (depend on Pydantic internals)
# ---------------------------------------------------------------------------

class TestLessCertainExpectations:
    """If one of these fails, check the Pydantic version before suspecting the models."""

    def test_integer_bound_accepted_for_float_field(self):
        assert Criterion(min=198).min == 198.0

    def test_integer_bound_from_json(self):
        g = ReadinessGate.model_validate_json(json.dumps(good_gate()))
        assert g.criteria["H_eff"].min == 100.0

    def test_bool_bound_rejected(self):
        with pytest.raises(ValueError):
            Criterion(min=True)

    def test_numeric_fields_accept_int_and_float(self):
        r = VerificationRecord.model_validate(good_record(count_chi=5, residual_chi=0.0))
        assert r.count_chi == 5 and r.residual_chi == 0.0

    def test_no_model_rebuild_needed_at_import(self):
        """Import already ran model_rebuild(); this just confirms validation works."""
        VerificationRecord.model_validate(good_record())


# ---------------------------------------------------------------------------
# Known-answer checks on real records (opt-in, read-only)
# ---------------------------------------------------------------------------

_FORBIDDEN_PARTS = ("heldout", "held_out", "held-out")


def _load_records(path_str):
    path = Path(path_str)
    if any(part in str(path).lower() for part in _FORBIDDEN_PARTS):
        pytest.fail(f"refusing to read path that looks held-out: {path}")
    if path.is_dir():
        files = sorted(p for p in path.rglob("*.json")
                       if not any(x in str(p).lower() for x in _FORBIDDEN_PARTS))
        return [json.loads(p.read_text()) for p in files]
    data = json.loads(path.read_text())
    return data if isinstance(data, list) else data.get("records", data)


def _parse_all(raw):
    parsed, failures = [], []
    for i, rec in enumerate(raw):
        try:
            parsed.append(VerificationRecord.model_validate(rec))
        except ValueError as exc:
            failures.append((i, str(exc)[:200]))
    return parsed, failures


canonical_dir = os.environ.get("STAGE5_CANONICAL_RECORDS")
ckpt10_dir = os.environ.get("STAGE5_CHECKPOINT10_RECORDS")


@pytest.mark.skipif(not canonical_dir, reason="STAGE5_CANONICAL_RECORDS not set")
def test_canonical_checkpoint_known_answer():
    parsed, failures = _parse_all(_load_records(canonical_dir))
    assert not failures, f"{len(failures)} records failed to parse: {failures[:3]}"
    statuses = [r.status for r in parsed]
    assert len(parsed) == 30
    assert statuses.count("VERIFIED") == 28
    assert statuses.count("NOT VERIFIED") == 2


@pytest.mark.skipif(not ckpt10_dir, reason="STAGE5_CHECKPOINT10_RECORDS not set")
def test_checkpoint10_known_answer():
    """Read-only. Does NOT promote checkpoint 10 to canonical."""
    parsed, failures = _parse_all(_load_records(ckpt10_dir))
    assert not failures, f"{len(failures)} records failed to parse: {failures[:3]}"
    statuses = [r.status for r in parsed]
    assert len(parsed) == 247
    assert statuses.count("VERIFIED") == 235
    assert statuses.count("NOT VERIFIED") == 12
    nv = [r for r in parsed if r.status == "NOT VERIFIED"]
    at_floor = [r for r in nv if r.lowest_zero is not None and r.lowest_zero <= 0.1]
    assert len(at_floor) == 10
