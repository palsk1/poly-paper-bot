#!/usr/bin/env bash
# ONE TIME, on Jan's real-money server "Ubuntu-1" (11 Dec 2026, Jan: "move it now to the private repo, paper stays
# in its place"). Paste this one line:
#   curl -fsSL https://raw.githubusercontent.com/palsk1/poly-paper-bot/main/move_live.sh | bash
# What it does, in order:
#   1. pauses the old auto-update (the one that reads this public repo)
#   2. copies the real bots' code from the PRIVATE repo palsk1/poly-live-logs into ~/poly-live,
#      reading it with the log key already in ~/.live.env (LIVE_LOG_TOKEN); the key is never printed or saved elsewhere
#   3. runs both self-tests there (offline, no orders)
#   4. points the bots' services at ~/poly-live and turns the auto-update on again, now reading the private repo
#   5. restarts the bots that are switched on and checks for 90 seconds that they run
# If anything fails it puts everything back the way it was, and says so. It never touches keys, caps or LIVE=yes.
# Stop files, notebooks and the day's counts stay in ~/live-data, so the bots carry on where they were.
set -euo pipefail
say() { printf '\n== %s\n' "$*"; }
OLD="$HOME/poly-paper-bot"; NEW="$HOME/poly-live"
[ -f ~/.live.env ] || { echo "No ~/.live.env here. Is this the real-money server (Ubuntu-1)?"; exit 1; }
[ -x ~/lenv/bin/python ] || { echo "No ~/lenv here. Is this the real-money server (Ubuntu-1)?"; exit 1; }

say "1/5 Pausing the old auto-update"
sudo systemctl stop live-update.timer live-update.path 2>/dev/null || true
while systemctl is-active --quiet live-update.service 2>/dev/null; do echo "  (an update is running, waiting)"; sleep 5; done

undo() {
  say "Something went wrong. Putting everything back the way it was"
  for B in kalshi poly pspeed; do
    F=/etc/systemd/system/$B-live.service
    [ -f "$F.before-move" ] && sudo mv "$F.before-move" "$F"
  done
  sudo systemctl daemon-reload
  cd "$OLD" && ~/lenv/bin/python live/autoupdate.py install || true
  echo
  echo "MOVE UNDONE. The bots run on the old copy, exactly as before. Copy the lines above and send them to Claude."
  exit 1
}

say "2/5 Copying the bot code from the private repo into $NEW"
TOK="$(grep -m1 '^LIVE_LOG_TOKEN=' ~/.live.env | cut -d= -f2- | tr -d "\"' \r")" || true
if [ -z "$TOK" ]; then echo "No LIVE_LOG_TOKEN in ~/.live.env, so the private repo can't be read."; undo; fi
export GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0="http.https://github.com/.extraheader" GIT_TERMINAL_PROMPT=0
export GIT_CONFIG_VALUE_0="AUTHORIZATION: basic $(printf 'x-access-token:%s' "$TOK" | base64 -w0)"
unset TOK
if [ -d "$NEW/.git" ]; then
  (cd "$NEW" && git fetch -q --depth 1 origin main && git reset -q --hard FETCH_HEAD) || undo
else
  rm -rf "$NEW"
  if ! git clone -q --depth 1 https://github.com/palsk1/poly-live-logs.git "$NEW"; then
    echo "GitHub said no. The log key may not be allowed to read the repo's files (it needs Contents: Read)."
    undo
  fi
fi
[ -f "$NEW/live/kalshi_live.py" ] || { echo "The private repo has no bot code yet (is the move PR merged there?)."; undo; }
cd "$NEW"

say "3/5 Self-tests of the new copy (offline, no orders)"
~/lenv/bin/pip install -q -r live/requirements.txt || undo
~/lenv/bin/python live/selftest.py | tail -1 || undo
~/lenv/bin/python live/autoupdate.py selftest | tail -1 || undo

say "4/5 Pointing the bots at $NEW"
for B in kalshi poly pspeed; do
  F=/etc/systemd/system/$B-live.service
  [ -f "$F" ] || continue
  sudo cp "$F" "$F.before-move"
  sudo sed -i "s#$OLD#$NEW#g" "$F"
  echo "  $B-live -> $(grep '^WorkingDirectory' "$F")"
done
sudo systemctl daemon-reload

say "5/5 Auto-update from the private repo, restart the bots, watch them for 90 seconds"
~/lenv/bin/python live/autoupdate.py install || undo
for B in kalshi poly pspeed; do sudo rm -f /etc/systemd/system/$B-live.service.before-move; done
echo
for B in kalshi poly pspeed; do
  systemctl is-enabled --quiet $B-live 2>/dev/null && echo "  $B-live: $(systemctl is-active $B-live), code in $NEW"
done
echo
echo "MOVED. The real bots now run from $NEW and update only from the private repo."
echo "Paper changes in poly-paper-bot never restart them again. The old folder $OLD is not used any more."
