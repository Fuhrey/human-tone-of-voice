#!/bin/bash
# usage: timing.sh <iteration-dir> <agent-id> <tokens> <ms> [more triples...]
it=$1; shift
while [ $# -ge 3 ]; do
  d=$(grep "^$1 " $it/agent_map.txt | cut -d' ' -f2); mkdir -p $it/$d
  echo "{\"total_tokens\": $2, \"duration_ms\": $3, \"total_duration_seconds\": $(python3 -c "print(round($3/1000,1))")}" > $it/$d/timing.json
  echo "saved $d"; shift 3
done
