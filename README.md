# JARVIX AIM OPTIMIZER

A square, black-and-red Windows desktop assistant for Free Fire on BlueStacks.

## Features
- 820 × 820 square gaming-style interface
- Animated loading/progress screen
- Opens the JARVIX YouTube channel after loading
- Password gate (default demo password: `9233`)
- Overview, Aim Guide, BlueStacks, and Windows tabs
- Opens Windows mouse and power settings
- Optional BlueStacks launch from common install locations
- Safe checklist; no registry edits, game-file changes, injection, macros, or auto-aim

## Requirements
- Windows 10/11 64-bit
- Python 3.10 or newer
- Internet connection for opening the channel

## Run from source
Open PowerShell in this folder:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python app.py
```

## Build AimOptimizer.exe
```powershell
.\build.bat
```

The executable will be created at:

`dist\AimOptimizer.exe`

Or build manually:

```powershell
pyinstaller --noconfirm --clean --onefile --windowed --name AimOptimizer app.py
```

## GitHub
1. Create a new empty GitHub repository named `JARVIX-AIM-OPTIMIZER`.
2. Extract this project folder.
3. In PowerShell, run:

```powershell
git init
git add .
git commit -m "Initial JARVIX Aim Optimizer project"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/JARVIX-AIM-OPTIMIZER.git
git push -u origin main
```

Replace `YOUR-USERNAME` with your GitHub username.

## Important security note
The password is hard-coded in `app.py` for a simple local demo. Anyone who can inspect the executable/source can discover it. It is not account security or DRM. To change it, edit `APP_PASSWORD`.

## Safety and fair play
This project is a settings and practice assistant. It does not guarantee headshots or modify Free Fire. It deliberately avoids registry tweaks, game memory editing, DLL injection, auto-aim, recoil scripts, and macros. Windows and emulator settings should be changed manually and cautiously.


## Build automatically on GitHub (no local Python required)

1. Push this project to your GitHub repository's `main` branch.
2. Open the repository on GitHub and select **Actions**.
3. Select **Build JARVIX AimOptimizer.exe**.
4. If it did not start automatically, choose **Run workflow**.
5. Wait for the workflow to finish successfully.
6. Open the completed workflow run and find **Artifacts** at the bottom.
7. Download `JARVIX-AimOptimizer-Windows` and extract it. It contains `AimOptimizer.exe`.

The workflow is in `.github/workflows/build.yml`. It runs on GitHub's Windows runner and uploads the EXE as a downloadable artifact for 30 days.
