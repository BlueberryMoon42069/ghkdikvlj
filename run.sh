#!/usr/bin/env bash
set -e
# Create venv if missing
if [ ! -d ".venv" ]; then
  python3 -m venv .venv
fi
. .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
# Ensure system tkinter is installed on Linux if needed
echo "If you see Tkinter errors, install the system package (e.g. sudo apt-get install python3-tk)"
python solar_model_gui.py
