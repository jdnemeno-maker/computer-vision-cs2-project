# computer-vision-cs2-project
College project for computer vision.

## Set up
THE SET UP CURRENTLY ONLY WORKS ON WINDOWS

Run these commands from the project root.
This will be for setting up a virtual environment.

```powershell
python -m venv .venv
```

### Windows
Activate virtual environment

```powershell
.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, allow it for the current PowerShell session:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\Scripts\Activate.ps1
```

After activation, your terminal prompt should begin with `(.venv)`.

Download required libraries (you should do this each time this updates)
```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Deactivate the virtual environment when finished
```bash
deactivate
```

### Running the Program
1. Before running, you need to update 'main.py' so that it uses your in-game settings
2. You also need to have the window for Counter Strike 2 open in order to use the program, otherwise it will throw an error
3. You can run 'main.py' when you finish the steps

### Using the Aim Trainer
Refer to 'Aim Trainer/AIMSETUP.txt' to set up an in-game script for testing the program