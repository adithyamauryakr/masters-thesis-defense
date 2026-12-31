#!/usr/bin/env bash
# Render the animations.  ./render.sh            all scenes, 1080p
#                         ./render.sh Hungarian  one scene
#                         Q=l ./render.sh        fast low-quality preview
cd "$(dirname "$0")" || exit 1
Q=${Q:-h}; case $Q in l) D=480p15;; m) D=720p30;; *) D=1080p30;; esac
PY=.venv/Scripts/python.exe; [ -x $PY ] || PY=.venv/bin/python
FPS=(); [ "$Q" = h ] && FPS=(--fps 30)
one() { # each scene gets its own media folder, so parallel renders cannot clash
  s=$1; f=$(grep -l "^class $s(" story.py algorithms.py) || { echo "no scene $s"; return 1; }
  $PY -m manim -q$Q "${FPS[@]}" --media_dir media/$s $f $s >media-$s.log 2>&1 &&
    cp media/$s/videos/${f%.py}/$D/$s.mp4 ../public/video/ && echo "ok   $s" && rm media-$s.log ||
    { echo "FAIL $s (see anim/media-$s.log)"; return 1; }
}
[ $# -gt 0 ] || set -- $(grep -ho "^class [A-Za-z]*(Reel)" story.py algorithms.py | sed 's/class //;s/(Reel)//')
pids=(); rc=0; mkdir -p ../public/video
for s in "$@"; do one "$s" & pids+=($!); while [ "$(jobs -rp | wc -l)" -ge 5 ]; do sleep 0.3; done; done
for p in "${pids[@]}"; do wait $p || rc=1; done
exit $rc
