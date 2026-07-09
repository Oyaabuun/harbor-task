#!/bin/bash
set -uo pipefail

# Ensure the verifier log directory exists
mkdir -p /logs/verifier

# Run pytest using pytest-json-ctrf to output ctrf.json report
RC=0
pytest /tests/test_outputs.py --ctrf /logs/verifier/ctrf.json -rA || RC=$?

# Write reward based on pytest exit code
if [ $RC -eq 0 ]; then
  echo 1 > /logs/verifier/reward.txt
else
  echo 0 > /logs/verifier/reward.txt
fi
