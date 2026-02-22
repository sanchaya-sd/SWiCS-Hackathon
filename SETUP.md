# 🚀 Installation & Setup Guide

## Project Structure

```
Swics Hackathon/
├── app.py                 # Main Streamlit web application
├── scheduler.py           # Smart scheduling algorithm & core logic
├── data_manager.py        # Data persistence and export functionality
├── demo.py               # Command-line demo of the scheduler
├── requirements.txt      # Python package dependencies
├── run.bat               # Quick start script for Windows
├── QUICKSTART.md         # 2-minute quick start guide
├── README.md             # Detailed documentation
└── SETUP.md              # This file
```

## Prerequisites

### System Requirements
- **OS**: Windows, macOS, or Linux
- **Python**: Version 3.8 or higher
- **RAM**: 1GB minimum (256MB actual usage)
- **Disk Space**: ~500MB for dependencies

### Check Your Python Version

**Windows Command Prompt:**
```bash
python --version
```

**macOS/Linux Terminal:**
```bash
python3 --version
```

Should show `Python 3.8.0` or higher.

## Installation Steps

### 1. Install Python (if needed)

**Windows:**
- Download from https://www.python.org/downloads/
- Run installer
- **Important**: Check "Add Python to PATH"
- Click "Install Now"

**macOS:**
```bash
brew install python3
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt-get update
sudo apt-get install python3 python3-pip
```

### 2. Clone or Download Project

**Option A: Git (if installed)**
```bash
git clone <repository-url>
cd Swics\ Hackathon
```

**Option B: Manual Download**
1. Download ZIP file from GitHub/repository
2. Extract to a folder
3. Open Command Prompt/Terminal
4. Navigate to the folder:
   ```bash
   cd path/to/Swics\ Hackathon
   ```

### 3. Install Dependencies

**Windows (Using run.bat):**
```bash
run.bat
```
This automatically installs dependencies and runs the app.

**Manual Installation (All Platforms):**
```bash
pip install -r requirements.txt
```

If you have both Python 2 and 3:
```bash
pip3 install -r requirements.txt
```

### 4. Run the Application

**Option A: Automatic (Windows)**
Double-click `run.bat`

**Option B: Command Line**
```bash
streamlit run app.py
```

The app will:
1. Print "Streamlit is running..." in the terminal
2. Automatically open in your default browser
3. Show the timetable app interface

If it doesn't open automatically, go to: **http://localhost:8501**

## Verification

After installation, test with the demo:

```bash
python demo.py
```

This will:
- Show the scheduling algorithm in action
- Display a sample timetable
- Show task prioritization
- Print analytics

Expected output: A formatted 7-day schedule with all tasks scheduled optimally.

## Configuration

### Default Settings

The app comes pre-configured with:

**Constraints:**
- School: Monday-Friday, 9 AM - 3 PM
- Lunch: Daily, 12 PM - 1 PM

You can add more constraints in the app's "Set Constraints" tab.

### Customization

#### Change Start Time
Edit `QUICKSTART.md` → change example

#### Modify Default Constraints
In `app.py`, find this section:
```python
if 'constraints' not in st.session_state:
    st.session_state.constraints = [
        Constraint("School", 9, 15, [...]),
        ...
    ]
```

#### Adjust Scoring Algorithm
In `scheduler.py`, modify `calculate_task_score()` method to change how tasks are prioritized.

## Troubleshooting

### "Python not found"

**Windows:**
- Reinstall Python with "Add to PATH" checked
- Or use full path: `C:\Python39\python.exe --version`

**macOS/Linux:**
- Use `python3` instead of `python`
- Or: `alias python=python3`

### "Streamlit not found"

```bash
pip install streamlit
```

Or if you have multiple Python versions:
```bash
pip3 install streamlit
```

### Port 8501 already in use

Run on different port:
```bash
streamlit run app.py --server.port 8502
```

### App won't start

1. Check Python installation:
   ```bash
   python --version
   ```

2. Check dependencies:
   ```bash
   pip list | grep streamlit
   ```

3. Reinstall dependencies:
   ```bash
   pip install --upgrade -r requirements.txt
   ```

4. Check for errors in console
5. Try restarting terminal/command prompt

### Slow Performance

- This app runs locally with no server overhead
- Should be instant on most machines
- If slow, check system resources
- Close other applications

### Tasks not saving

Data is stored in `timetable_data/` folder automatically.
If missing, create it:
```bash
mkdir timetable_data
```

## First Run Checklist

- [ ] Python installed and verified
- [ ] Dependencies installed (`pip install -r requirements.txt`)
- [ ] App runs (`streamlit run app.py`)
- [ ] Browser shows timetable interface
- [ ] Can add a task
- [ ] Can add a constraint
- [ ] Can generate a schedule
- [ ] Demo works (`python demo.py`)

## Performance Tips

1. **Faster Schedule Generation**
   - Keep task list under 20 items initially
   - Use reasonable deadlines

2. **Better Predictions**
   - Complete tasks regularly
   - Maintain accurate constraints
   - Update task durations as you learn

3. **Optimal Settings**
   - 5-10 tasks per week
   - 3-5 active constraints
   - 7-14 day planning horizon

## Updating the App

### Get Latest Version
```bash
git pull origin main
```

### Update Dependencies
```bash
pip install --upgrade -r requirements.txt
```

## Uninstalling

**Keep your data:**
```bash
# Just remove the app files, keep timetable_data/ folder
rm -r app.py scheduler.py *.md requirements.txt
```

**Remove everything:**
```bash
# Remove entire folder
rm -r "Swics Hackathon"
```

**Uninstall Python packages:**
```bash
pip uninstall streamlit pandas python-dateutil
```

## Next Steps

1. ✅ Complete installation
2. 📖 Read [QUICKSTART.md](QUICKSTART.md) for 3-step guide
3. 🎯 Add your tasks and constraints
4. 📅 Generate your first schedule
5. 💡 Use the schedule for one week
6. 📊 Check analytics for insights

## Getting Help

### Documentation
- **QUICKSTART.md** - Fast setup (2 minutes)
- **README.md** - Full documentation
- **demo.py** - See algorithm in action

### Common Questions

**Q: Can I use this on mobile?**
A: Yes! Run on computer, access from phone via network IP

**Q: Will my data transfer between devices?**
A: Manual export available in the app (save as JSON/CSV)

**Q: Can I undo changes?**
A: Yes, change constraints/tasks anytime and regenerate

**Q: How do I backup my schedules?**
A: Use "Export to CSV" or "Export to JSON" in the analytics tab

## System Information

### Tested On
- Windows 10/11
- macOS 10.15+
- Ubuntu 20.04+
- Python 3.8, 3.9, 3.10, 3.11

### Dependencies
- **Streamlit** - Web interface
- **Pandas** - Data handling
- **Python-dateutil** - Date operations

### File Sizes
- Source code: ~30KB
- With dependencies: ~300MB (first installation)

---

## Running in Background

### Windows
```batch
start pythonw.exe -m streamlit run app.py
```

### macOS/Linux
```bash
streamlit run app.py &
```

## Advanced Configuration

### Custom Theme
Edit Streamlit config: `~/.streamlit/config.toml`

### Larger Datasets
For 50+ tasks, increase timeout in `run.bat`:
```batch
streamlit run app.py --client.toolbarMode=minimal --logger.level=warning
```

**Ready to go!** 🚀 Run `run.bat` or `streamlit run app.py` to start!
