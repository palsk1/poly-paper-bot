#!/usr/bin/env bash
# Ask-only parlay test (quoter/asker.py): asks for prices, never buys, stops by itself after 8 days.
# On the combo listener box (NOT the real-money box), paste:   bash ~/poly-paper-bot/quoter/asker_setup.sh
# Run it again any time: it keeps a login that works.   Start over with a new login:   rm ~/.asker.env
set -euo pipefail
cd ~/poly-paper-bot
if systemctl is-enabled --quiet live-update.timer 2>/dev/null; then
  echo "This is the real-money box. Use the combo listener box. Nothing changed."; exit 1
fi
~/qenv/bin/python quoter/asker.py selftest
if ! grep -q '^POLY_API_KEY=' ~/.asker.env 2>/dev/null; then
  ~/qenv/bin/python quoter/make_creds.py asker
fi
chmod 600 ~/.asker.env
# the listener's GitHub token, so the answers reach the repo too
if ! grep -q '^GITHUB_TOKEN=' ~/.asker.env && grep -q '^GITHUB_TOKEN=' ~/.quoter.env 2>/dev/null; then
  grep '^GITHUB_TOKEN=' ~/.quoter.env >> ~/.asker.env
fi
echo; echo "Asking for one price now..."
~/qenv/bin/python quoter/asker.py check
sudo tee /etc/systemd/system/asker.service >/dev/null <<UNIT
[Unit]
Description=Ask-only parlay test (asks for prices, never buys)
After=network-online.target
Wants=network-online.target

[Service]
User=$USER
WorkingDirectory=$HOME/poly-paper-bot
EnvironmentFile=$HOME/.asker.env
Environment=DATA_DIR=$HOME/asker-data
Environment=LISTEN_DIR=$HOME/quoter-data
ExecStart=$HOME/qenv/bin/python -u quoter/asker.py run
Nice=10
Restart=always
RestartSec=60

[Install]
WantedBy=multi-user.target
UNIT
sudo systemctl daemon-reload
sudo systemctl enable --now asker
sleep 5
echo; echo "The test is: $(systemctl is-active asker). It stops asking by itself after 8 days."
echo "Stop it now:  sudo systemctl disable --now asker"
