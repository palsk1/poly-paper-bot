#!/usr/bin/env bash
# ONE TIME, on a listening box (combo listener or speed check; NOT the real-money box): the box picks up new
# code by itself from now on. Paste this one line:
#   curl -fsSL https://raw.githubusercontent.com/palsk1/poly-paper-bot/main/quoter/autoupdate_setup.sh | bash
# It moves the box to the newest code, tests it, restarts the listeners and checks them after 90 seconds.
set -euo pipefail
cd ~/poly-paper-bot
timeout 900 git fetch -q --depth 1 origin main
git reset -q --hard FETCH_HEAD
~/qenv/bin/python quoter/autoupdate.py selftest | tail -1
~/qenv/bin/python quoter/autoupdate.py install
