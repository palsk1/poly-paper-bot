#!/usr/bin/env bash
# Copy test (listen only, no key, no orders): adds the always-on service `copywatch` next to the combo listener.
# On the combo box (combo-check-24plan), paste this one line:
#   curl -fsSL https://raw.githubusercontent.com/palsk1/poly-paper-bot/main/quoter/copy_setup.sh | bash
# The combo listener keeps running, it is not touched.
set -euo pipefail
if [ -e ~/.live.env ]; then echo "This is the real-money box. Nothing was changed. Use the combo box (combo-check-24plan)."; exit 1; fi
cd ~/poly-paper-bot
echo "Getting the newest code (can take a few minutes)..."
timeout 900 git fetch -q --depth 1 origin main
git reset -q --hard FETCH_HEAD
~/qenv/bin/pip install -q websockets
~/qenv/bin/python quoter/copywatch.py selftest
touch ~/.quoter.env
grep -q '^GITHUB_TOKEN=.' ~/.quoter.env || echo "NOTE: no GITHUB_TOKEN in ~/.quoter.env, so nothing will be uploaded. Tell Claude."
sudo tee /etc/systemd/system/copywatch.service >/dev/null <<UNIT
[Unit]
Description=Copy test for one Polymarket wallet (listen only, no money moves)
After=network-online.target
Wants=network-online.target

[Service]
User=$USER
WorkingDirectory=$HOME/poly-paper-bot
EnvironmentFile=$HOME/.quoter.env
Environment=COPY_DIR=$HOME/copy-data
ExecStart=$HOME/qenv/bin/python -u quoter/copywatch.py run
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
UNIT
sudo systemctl daemon-reload
sudo systemctl enable copywatch 2>/dev/null
sudo systemctl restart copywatch
sleep 8
echo
if systemctl is-active -q copywatch; then echo "OK: the copy test is running. Nothing more to do here."
else echo "It did NOT start. Send Claude a screenshot of this:"; sudo journalctl -u copywatch -n 15 --no-pager; fi
echo "Stop it for good with:  sudo systemctl disable --now copywatch"
