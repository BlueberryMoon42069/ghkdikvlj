# solar calc

This repository contains a small utility and a Tkinter-based GUI application to compare utility electricity costs with a solar system (solar_model_gui.py).

Requirements
- Python 3.8+
- tkinter (system package on many Linux distros)
- matplotlib

Quickstart

1. Clone the repository:

```bash
git clone https://github.com/BlueberryMoon42069/ghkdikvlj.git
cd ghkdikvlj
```

2. Create a virtual environment and install dependencies (Unix/macOS):

```bash
python3 -m venv .venv
. .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
```

On Windows (PowerShell):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install --upgrade pip
pip install -r requirements.txt
```

3. Run the GUI:

```bash
python solar_model_gui.py
```

Notes
- If you get Tkinter errors on Linux, install the system package (Debian/Ubuntu):
  `sudo apt-get install python3-tk`
- The GUI requires a display. If you are running on a headless server, either use X11 forwarding or modify the script to use a non-interactive backend and save plots.
