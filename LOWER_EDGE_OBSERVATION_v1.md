# OBSERVATION (not a rule change): lower-contour cases in the development run

Rule as recorded: the verification contour's lower edge is t = 0.1, and a class is NOT VERIFIED if its lowest zero is at or below 0.1. Both cases below were judged under that rule unchanged.

| Class | List position | Lowest zero | Argument count | Included zeros (chi) | Status |
|---|---|---|---|---|---|
| 1155\|1.1.1.5 | 13 | 0.066217 | 220 | 221 | NOT VERIFIED |
| 1155\|1.1.2.5 | 22 | 0.036474 | 220 | 221 | NOT VERIFIED |

Observation: in both cases a zero lies below the lower contour edge, and the argument count is one less than the included-zero count. This is consistent with the lower edge not enclosing that zero. It is not yet established that the failure is caused by the edge rather than by another part of the procedure. Status: documentation only. No change to the boundary, rule or any record. Question for a separate technical review after the batch, using the recorded diagnostics and the original verification procedure.
