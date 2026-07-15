#!/bin/bash
set -euo pipefail

# The solution folder is copied to /solution by the Oracle agent; resolve
# solve.py relative to this script so the mount point doesn't matter.
python3 "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/solve.py"
