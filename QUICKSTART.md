# ⚡ Quick Start Guide

Get your Smart Timetable Maker running in 2 minutes!

## Option 1: Windows Batch File (Easiest)
1. Double-click `run.bat` in the project folder
2. Wait for dependencies to install (first time only)
3. Browser opens automatically at `http://localhost:8501`
4. Start adding tasks!

## Option 2: Command Line

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

**Note:** The image import feature requires Tesseract OCR. See [OCR_SETUP.md](OCR_SETUP.md) for optional setup.

### Step 2: Run the App
```bash
streamlit run app.py
```

### Step 3: Open in Browser
The app automatically opens at `http://localhost:8501`

## Getting Started in 3 Steps

### Step 1️⃣ Set Your Constraints (⚙️ Tab)
First, tell the app when you're busy:
- **School**: Mon-Fri, 9am-3pm
- **Lunch**: Every day, 12-1pm
- **Sleep**: Every day, 11pm-7am (optional)

Click "Add Constraint" for each one.

### Step 2️⃣ Add Your Tasks (📝 Tab)
Now add what you need to do:

Example tasks:
- Math Homework: 2 hours, High priority, due in 3 days
- Science Report: 3 hours, High priority, due in 5 days
- Reading: 1 hour, Low priority, due in 10 days
- Exercise: 1 hour, Medium priority, due in 2 days

Click "Add Task" for each one.

### Step 3️⃣ View Your 7-Day Calendar (📅 Tab)
The app automatically creates your schedule!
- See all 7 days at once
- Color-coded tasks by category
- See constraints (school, lunch, etc.)
- Weekly stats and daily breakdown
- Export to CSV for your regular calendar

## What You Can Do

### 📝 Task Management
- Add multiple tasks with different priorities
- Set deadlines (the app schedules based on urgency)
- Tasks spread automatically across available days
- Categories: Work, Study, Exercise, Personal, Chores

### ⚙️ Constraints
- School/Classes
- Meal times (Breakfast, Lunch, Dinner)
- Sleep schedule
- Exercise time
- Work shifts
- Anything else that takes up time!

### 📅 View Your 7-Day Calendar
**What you'll see:**
- All 7 days in one grid view
- Color-coded tasks:
  - 🔴 Red = Work
  - 🔵 Teal = Study
  - 🟢 Green = Exercise
  - 🟡 Yellow = Personal
  - 🟠 Orange = Constraints (school, lunch, etc.)

- Quick stats:
  - Total tasks
  - Total work hours
  - Average per day
  - Busiest day

### 📸 Import from Image (NEW!)
Upload a photo of your timetable or to-do list:
1. Go to "📸 Import from Image" tab
2. Upload a clear image (JPG, PNG, etc.)
3. App extracts text automatically
4. Review and customize tasks
5. Click "Add All Tasks" to import

**Best for:**
- Photos of printed timetables
- Scanned documents
- To-do lists on paper

### 📊 Analytics
- Task statistics
- Work by category
- Priority distribution
- Learn from completed tasks
- Predictions for future scheduling

## Tips for Best Results

✅ **Do This:**
- Be realistic with time estimates
- Update constraints to match your actual schedule
- Set clear deadlines
- Adjust priorities based on importance
- For image import: use clear, well-lit photos

❌ **Don't Do This:**
- Add too many high-priority tasks (scheduler will struggle)
- Set impossible deadlines
- Over-constrain your time
- Use blurry images for OCR
- Screenshot images at low resolution

## What's New: 7-Day Calendar

Instead of viewing one day at a time, you now see:

**Monday** | **Tuesday** | **Wednesday** | **Thursday** | **Friday** | **Saturday** | **Sunday**
---|---|---|---|---|---|---
Math 9-11 | Essay 2-4 | Reading | Exercise | Math | Clean | Free!
Science 2-3 | Science | Study | 7-8pm | Essay |  |
Lunch | Lunch | Lunch | Lunch | Lunch | Lunch | Lunch

Each task shows:
- What time it's scheduled
- How long it takes
- What category it is

## Image Import Examples

**Works Great:**
- ✅ Photo of a printed timetable
- ✅ Scanned PDF of your to-do list
- ✅ Picture of a whiteboard schedule
- ✅ Screenshot of a homework list

**May Not Work:**
- ❌ Blurry or low-light photos
- ❌ Handwritten text (unless very clear)
- ❌ Text at an angle
- ❌ Very light colored text

**Pro Tips:**
- Use good lighting when taking photos
- Keep the camera straight (not tilted)
- Make sure text is clear and readable
- Photos of printed material work best

## Keyboard Shortcuts

While in the Streamlit app:
- **R**: Regenerate schedule
- **C**: Clear focus (deselect)
- **?**: Help menu

## Troubleshooting

**"No tasks scheduled"**
- Add more free time (reduce constraints)
- Increase deadlines
- Check that deadlines aren't in the past

**Image import not working**
- Try a clearer image
- Make sure text is readable
- For OCR features, see [OCR_SETUP.md](OCR_SETUP.md)

**App crashes**
- Close and reopen
- Make sure Python 3.8+ installed
- Check requirements: `pip install -r requirements.txt`

**Can't see the app**
- Open browser to `http://localhost:8501`
- Check terminal for error messages
- Try different browser (Chrome/Firefox preferred)

## Next Steps

1. **Set your actual constraints**
2. **Add your real tasks**
3. **Generate your first schedule**
4. **Try the calendar view**
5. **Test image import** (optional)
6. **Review and adjust as needed**
7. **Use the schedule for one week**
8. **Mark tasks complete to improve predictions**

---

Need Help?
- Check the [README.md](README.md) for detailed information
- See [OCR_SETUP.md](OCR_SETUP.md) for image import setup
- Review the Analytics tab for insights
- Start simple with 3-5 tasks

**Happy scheduling! 📅✨**

