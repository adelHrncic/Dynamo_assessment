#!/bin/bash

# pytest and pytest-json-ctrf are baked into the environment image
# (environment/Dockerfile), so no network is needed at verify time.

mkdir -p /logs/verifier

pytest /tests/test_outputs.py -rA --ctrf /logs/verifier/ctrf.json
PYTEST_EXIT=$?

if [ "$PYTEST_EXIT" -eq 0 ]; then
  echo 1 > /logs/verifier/reward.txt
else
  echo 0 > /logs/verifier/reward.txt
fi
