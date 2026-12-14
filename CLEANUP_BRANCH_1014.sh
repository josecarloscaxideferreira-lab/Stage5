#!/usr/bin/env bash
# Run in your own clone of branch 1014. Moves the two superseded v1 archives into history/ after checking their hashes,
# then replaces the stale root SUMMARY.json. Stop if any check fails.
set -euo pipefail
git checkout 1014 && git pull
mkdir -p history
# hash checks before moving (14-record v1 = b591f417..., 17-record v1 = d5258277...)
echo "b591f417260e87d4*  RECORDS_DEV_ZERO_v1.tar.gz" | sha256sum -c --quiet -  || { echo "14-record archive does not match"; exit 1; }
echo "d5258277b7902b8a*  RECORDS_DEV_ZERO_v1.tar.gz-1.gz" | sha256sum -c --quiet - || { echo "17-record archive does not match"; exit 1; }
git mv RECORDS_DEV_ZERO_v1.tar.gz history/RECORDS_DEV_ZERO_v1_14records.tar.gz
git mv RECORDS_DEV_ZERO_v1.tar.gz.sha256 history/RECORDS_DEV_ZERO_v1_14records.tar.gz.sha256
git mv RECORDS_DEV_ZERO_v1.tar.gz-1.gz history/RECORDS_DEV_ZERO_v1_17records.tar.gz
git mv RECORDS_DEV_ZERO_v1.tar.gz-1.sha256 history/RECORDS_DEV_ZERO_v1_17records.tar.gz.sha256
cp SUMMARY_v2.json SUMMARY.json
git add SUMMARY.json history/
git commit -m "Records: v1 archives moved to history/; root SUMMARY.json replaced by the current summary"
git push
