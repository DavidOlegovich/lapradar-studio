#!/bin/bash
mkdir -p out; for S in ferrari-team-history wrc-super-licence-2027; do for L in ru en; do curl -s -o out/$S-$L.mp4 "https://lapradar.com/videos/$S-$L.mp4"; done; done; ls -la out
