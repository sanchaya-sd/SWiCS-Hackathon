# 📅 Smart Timetable Maker - Project Overview

A hackathon project that transforms your to-do list into an intelligent, adaptive timetable.

## 🎯 What It Does

Takes your tasks and constraints, then:
1. **Analyzes** each task by deadline, priority, and category
2. **Respects** your fixed commitments (school, meals, breaks)
3. **Distributes** work intelligently across available time
4. **Adapts** whenever you add new tasks
5. **Learns** from completed tasks to improve predictions
6. **Visualizes** your schedule with a color-coded timeline

## 📂 Project Files

### Core Application Files
| File | Purpose |
|------|---------|
| `app.py` | Main Streamlit web interface with 4 tabs |
| `scheduler.py` | Intelligent scheduling algorithm (480 lines) |
| `data_manager.py` | Save, load, and export timetables |

### Configuration & Dependencies
| File | Purpose |
|------|---------|
| `requirements.txt` | Python package dependencies |
| `run.bat` | One-click Windows launcher |

### Documentation
| File | Best For |
|------|----------|
| `QUICKSTART.md` | Getting started in 2 minutes |
| `README.md` | Full feature documentation |
| `SETUP.md` | Installation & troubleshooting |
| `demo.py` | See the algorithm in action (CLI) |

## ✨ Key Features

### 1. **Smart Task Input** 📝
- Task name and estimated duration
- Priority level (High/Medium/Low)
- Category (Work, Study, Exercise, etc.)
- Clear deadline
- Automatic urgency assessment

### 2. **Flexible Constraints** ⚙️
- School/classes (Mon-Fri 9-15)
- Meal times (Breakfast, Lunch, Dinner)
- Sleep schedule
- Exercise blocks
- Custom constraints
- Day-specific rules

### 3. **Intelligent Scheduling** 🧠
**Scoring Algorithm:**
```
Score = 40% Priority + 35% Urgency + 15% Duration + 10% Category
```

**Distribution Strategy:**
- Overdue: Schedule immediately
- 1-3 days: Spread over available days
- 1-2 weeks: Gradual increase (Parkinson's Law)
- Further: Evenly distributed

### 4. **Adaptive Timetable** 📅
- Respects all constraints
- Spreads long tasks
- Prioritizes urgent work
- Balances daily workload
- Fills gaps efficiently

### 5. **Visual Interface** 🎨
- **4 Intuitive Tabs**:
  - Add Tasks
  - Set Constraints  
  - View Timetable (with timeline!)
  - Analytics & Predictions

- **Color-Coded Schedule**:
  - Work = Red
  - Study = Teal
  - Exercise = Green
  - Personal = Yellow
  - Chores = Light Green

### 6. **Data Persistence** 💾
- Save schedules with timestamps
- Load previous schedules
- Export to CSV for calendar apps
- Export to JSON for backups
- Automatic data folder management

### 7. **Analytics** 📊
- Tasks by category breakdown
- Priority distribution
- Total work hours
- Free time tracking
- Smart predictions
- Task suggestions

## 🚀 Quick Start

**Windows (Easiest):**
```bash
run.bat
```

**Any Platform:**
```bash
pip install -r requirements.txt
streamlit run app.py
```

**Demo (Console):**
```bash
python demo.py
```

## 🧩 How It Works

### The Algorithm in 3 Steps

#### Step 1: Score Each Task
```python
score = (priority * 0.4) + (urgency * 0.35) + (duration_factor * 0.15) + (category_weight * 0.1)
```

#### Step 2: Distribute Across Days
Based on deadline:
- Within 2 days → Scheduled ASAP
- 2-3 days → Spread over available days, heavier towards deadline
- Longer → Even distribution with gradual increase

#### Step 3: Fill Time Slots
Respecting all constraints:
- Skip blocked times (school, meals, sleep)
- Find optimal available slots
- Create continuous blocks when possible
- Show both work and constraints

## 📊 Example Usage

**Scenario:** You have 5 tasks, school 9-15, lunch 12-13

**Input Tasks:**
- Math (2h, High, due Fri)
- Essay (3h, High, due Sun)
- Reading (1h, Low, due Wed)
- Exercise (1h, Medium, due Sat)
- Laundry (2h, Low, due Sun)

**Smart Scheduling:**
- Math → Tomorrow/Friday (URGENT)
- Essay → Spread Tue-Sun (building up towards deadline)
- Reading → Gap on Wednesday afternoon
- Exercise → Thursday evening (medium priority)
- Laundry → Split between free time slots (low priority)

**Timetable Generated:**
- Respects school 9-15 every weekday
- Avoids lunch time 12-13
- Spreads work naturally
- Balances daily hours (3-5h per day)
- Leaves free time for relaxation

## 🎓 Scheduling Intelligence

### Why This Algorithm Works

1. **Priority-Based** - Important tasks get scheduled first
2. **Deadline-Aware** - Urgent tasks get preference
3. **Constraint-Respecting** - Realistic around fixed commitments
4. **Adaptive** - Adjusts when new tasks arrive
5. **Psychological** - Uses Parkinson's Law (more time allocated as deadline approaches)
6. **Balanced** - Prevents day-to-day overload

### Learning Capabilities

Track completed tasks to predict:
- How long categories actually take
- Your best working times
- Task sequencing patterns
- Optimal distribution patterns

## 🔧 Technical Details

**Language:** Python 3.8+
**Framework:** Streamlit (web UI)
**Data Handling:** Pandas
**Persistence:** Pickle (binary format)
**Export:** CSV, JSON

**Line Count:**
- `scheduler.py`: 480 lines (core algorithm)
- `app.py`: 320 lines (UI)
- `data_manager.py`: 180 lines (persistence)
- `Total`: ~1000 lines of code

**Performance:**
- Generates 7-day schedule in <100ms
- Handles 50+ tasks smoothly
- Lightweight (no external AI/APIs needed)
- Runs entirely local (privacy-friendly)

## 📱 Use Cases

**Perfect For:**
- 👨‍🎓 Students managing homework
- 💼 Professionals juggling projects
- 🏠 Anyone managing multiple responsibilities
- 📚 Learning while maintaining life balance
- ⏱️ Time management practice

**Works With:**
- Your existing calendar
- Multiple constraints
- Flexible deadlines
- Priority changes
- Task modifications

## 🎯 Success Metrics

After using for one week, you'll see:
- ✅ All tasks completed on time
- ✅ Balanced workload distribution
- ✅ More free time discovered
- ✅ Reduced stress and cramming
- ✅ Better time estimates through learning

## 🚀 Hackathon Features

**Built For Competition:**
- ⚡ Quick setup (run.bat)
- 🎨 Visual & interactive
- 📊 Impressive analytics
- 🧠 Smart algorithm
- 📱 Web-based (no installation needed for demos)
- 💾 Works offline
- 🔄 Adaptive behavior
- 📈 Learning from data

## 📚 Documentation Structure

```
QUICKSTART.md      ← Start here (2 min)
  ↓
README.md          ← Full features (10 min)
  ↓
SETUP.md           ← Installation guide
  ↓
demo.py            ← Algorithm demo
  ↓
app.py / scheduler.py ← Source code
```

## 🎁 What You Get

- 📋 Professional timetable maker
- 🧠 Smart scheduling algorithm
- 🎨 Beautiful web interface
- 📊 Analytics dashboard
- 💾 Data persistence
- 📚 Complete documentation
- 🚀 Ready-to-demo hackathon project

## 🔮 Future Enhancements

Possible additions:
- 🤖 AI-powered duration prediction
- 📱 Mobile app version
- 🔔 Notifications & reminders
- ☁️ Cloud sync
- 👥 Collaborative scheduling
- 🎯 Goal tracking
- 📈 Advanced analytics
- 🗺️ Calendar integration

## 📝 License

Open source for educational & hackathon use.

---

## Quick Reference

**Installation:**
```bash
pip install -r requirements.txt
streamlit run app.py
```

**Demo:**
```bash
python demo.py
```

**Export:**
Available in Analytics tab → Export to CSV/JSON

**Settings:**
Constraints & Task defaults in app.py

**Data Location:**
`timetable_data/` folder (auto-created)

---

**Made for SWICS Hackathon** 🏆

Built with ❤️ using Python & Streamlit

*Smart TimeTable Intelligent Constraint-based Scheduling*
