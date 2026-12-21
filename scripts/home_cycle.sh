#!/bin/sh
# The live cycle run from your own computer, so that API-Football sees your home IP and not GitHub's shared
# runners (api-sports.io suspended the key for calls from shared/rotating IPs). Run by the Windows scheduled
# task that scripts/install_home_cycle.ps1 sets up; you can also run it by hand in Git Bash:
#   ./scripts/home_cycle.sh
# It never touches this folder's files: it works in a separate copy next to it (../astro-ml-cycle), always
# starting from GitHub's latest ledger, and pushes only ledger changes. Output goes to data/home_cycle.log.
# Keys come from .home_cycle.env in this folder (git-ignored), one KEY=value per line, e.g.
#   API_FOOTBALL_KEY=your-key
HERE=$(cd "$(dirname "$0")/.." && pwd)
if [ -x "$HERE/.venv/Scripts/python.exe" ]; then PY=$HERE/.venv/Scripts/python.exe
elif [ -x "$HERE/.venv/bin/python" ]; then PY=$HERE/.venv/bin/python
else echo "No .venv found in $HERE: run the install steps in README.md first."; exit 1; fi
ENVF=$HERE/.home_cycle.env
if [ ! -f "$ENVF" ]; then echo "Missing $ENVF (one line: API_FOOTBALL_KEY=your-key)."; exit 1; fi
# read KEY=value lines (Notepad may save Windows line endings); values are never printed
while IFS='=' read -r k v; do
  k=$(printf '%s' "$k" | tr -d '\r ' ); v=$(printf '%s' "$v" | tr -d '\r')
  case "$k" in ''|\#*) continue ;; esac
  export "$k=$v"
done < "$ENVF"
WORK=$(dirname "$HERE")/astro-ml-cycle
LOG=$HERE/data/home_cycle.log
mkdir -p "$HERE/data"
exec >>"$LOG" 2>&1
echo ""
echo "=== home cycle $(date -u +%Y-%m-%dT%H:%MZ) ==="
if [ ! -d "$WORK/.git" ]; then
  git -c core.autocrlf=false clone -q "$(git -C "$HERE" remote get-url origin)" "$WORK" || exit 1
  git -C "$WORK" config core.autocrlf false
fi
cd "$WORK" || exit 1
BRANCH=main
for attempt in 1 2; do
  # always start from GitHub's ledger, so the GitHub cycles and this one take turns instead of colliding
  git fetch -q origin $BRANCH && git reset -q --hard origin/$BRANCH || exit 1
  "$PY" scripts/fetch_data.py --live || exit 1
  "$PY" scripts/live.py cycle || exit 1
  git add ledger data/ref/team_founding_days.json
  if git diff --cached --quiet; then echo "nothing new to push"; exit 0; fi
  git -c user.name=home-cycle -c user.email=home-cycle@users.noreply.github.com \
      commit -q -m "ledger: home cycle $(date -u +%Y-%m-%dT%H:%MZ)"
  if git pull -q --rebase origin $BRANCH && git push -q origin HEAD:$BRANCH; then echo "pushed"; exit 0; fi
  git rebase --abort 2>/dev/null
  echo "GitHub's cycle pushed at the same time: starting again from its ledger (attempt $attempt)"
  sleep 30
done
echo "could not push this time; the next run tries again"
exit 1
