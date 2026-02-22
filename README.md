# 📅 Smart Timetable Maker

A hackathon project that automatically schedules your tasks into a timetable based on your constraints and priorities, with adaptive learning capabilities.

## Features

### 🎯 Smart Task Management
- Add tasks with duration, priority, category, and deadline
- Tasks are automatically scheduled based on urgency and importance
- Visual task list and analytics dashboard

### ⚙️ Constraint-Based Scheduling
- Define time constraints (school, meals, breaks, etc.)
- Specify which days constraints apply
- Scheduler respects all constraints when generating timetables
- Pre-configured with common constraints (School 9-15, Lunch 12-13)

### 📋 Intelligent Timetable Generation
- **Smart Distribution**: Long tasks are spread across multiple days
- **Deadline-Aware**: Tasks due soon get scheduled earlier
- **Priority Respecting**: High-priority tasks take precedence
- **Workload Balancing**: Even distribution of work to prevent burnout
- **Visual Timeline**: Color-coded schedule showing all tasks

### 🔄 Adaptive Learning
- Learns from completed tasks
- Predicts best times for different task categories
- Suggests next tasks based on deadlines and priorities
- Analyzes task patterns over time

### 📊 Analytics & Insights
- Task statistics by category and priority
- Weekly workload overview
- Free time tracking
- Predictive analytics for future scheduling

## Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Setup
1. Clone or download this project
2. Navigate to the project directory:
   ```bash
   cd Swics\ Hackathon
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

Start the Streamlit app:
```bash
streamlit run app.py
```

The application will open in your browser at `http://localhost:8501`

## How It Works

### 1. **Add Tasks** (Tab 1)
- Enter task name, duration, priority, and category
- Set a deadline
- Click "Add Task" to include it in the scheduler

### 2. **Set Constraints** (Tab 2)
- Define when you're busy or have fixed commitments
- Examples: School (9-15), Lunch (12-13), Sleep (0-7), Gym (5-6)
- Supports different constraints for different days

### 3. **Generate Timetable** (Tab 3)
- View your automatically generated schedule
- See daily breakdowns with specific times
- Visual timeline with color-coded tasks
- Weekly overview showing workload distribution

### 4. **Analytics** (Tab 4)
- View task statistics and breakdowns
- See distribution by category and priority
- Get smart predictions for future tasks

## Scheduling Algorithm

The scheduler uses a multi-factor scoring system:

```
Task Score = (40% Priority) + (35% Urgency) + (15% Duration Factor) + (10% Category)
```

**Priority**: User-set importance level
**Urgency**: Based on days until deadline (tasks due soon score higher)
**Duration Factor**: Longer tasks are scheduled earlier to avoid cramming
**Category**: Different categories have different time-sensitivity weights

### Distribution Strategy

- **Overdue tasks**: Scheduled ASAP
- **2-3 day deadline**: Spread across 2-3 days, with more work towards the end
- **Further deadlines**: Distributed evenly, with gradual increase towards deadline

## Project Structure

```
Swics Hackathon/
├── app.py              # Main Streamlit application
├── scheduler.py        # Smart scheduling engine
├── requirements.txt    # Python dependencies
└── README.md          # This file
```

## Architecture

### Task Class
Represents a task with properties:
- `name`: Task description
- `duration`: Hours needed to complete
- `priority`: Importance (0-1)
- `category`: Type of task
- `deadline`: When task must be completed

### Constraint Class
Represents a time constraint:
- `name`: Constraint name (e.g., "School")
- `start_hour`: When constraint starts (24-hour format)
- `end_hour`: When constraint ends
- `days`: Which days this constraint applies

### TimetableScheduler Class
Main scheduling engine with methods:
- `generate_schedule()`: Create optimal schedule
- `calculate_task_score()`: Rank tasks by importance
- `distribute_task_across_days()`: Spread work intelligently
- `get_predictions_for_category()`: Learn from history
- `suggest_next_tasks()`: Recommend what to do next

## Key Features Explained

### Adaptive Scheduling
The scheduler learns from completed tasks and gets better at:
- Predicting how long tasks of each category take
- Identifying your preferred working times
- Suggesting optimal scheduling patterns

### Constraints Handling
The algorithm:
1. Marks all constrained time slots as unavailable
2. Creates gaps in the schedule for breaks, meals, classes
3. Fits high-priority work around these fixed commitments
4. Suggests alternative time slots if primary options are blocked

### Workload Distribution
Rather than cramming all work into one day:
- Spreads tasks across available days
- Allocates more time closer to deadlines (Parkinson's Law principle)
- Balances workload across the week
- Prevents scheduling conflicts

## Example Usage

1. **Set up your constraints**:
   - School: Mon-Fri, 9-15
   - Lunch: Daily, 12-13
   - Sleep: Daily, 23-7

2. **Add your tasks**:
   - Math Homework (2h, High priority, due in 3 days)
   - Project Report (4h, Medium priority, due in 7 days)
   - Reading (1h, Low priority, due in 10 days)

3. **Generate timetable**: App automatically schedules tasks
   - Math Homework spreads across 2-3 days
   - Project Report gets more time closer to deadline
   - Reading fits in free time slots

4. **View schedule**: See day-by-day breakdown
   - Respects all constraints
   - Balances workload
   - Highlights urgent tasks

## Future Enhancement Ideas

- 📱 Mobile app version
- 🔔 Push notifications for task reminders
- 🤖 AI-powered task duration prediction
- 📈 Long-term patterns and behavior analysis
- ☁️ Cloud sync across devices
- 🎯 Goal tracking and reflection
- 🤝 Collaboration features for group projects
- 📊 Advanced analytics dashboard

## Tips for Best Results

1. **Be honest about task duration**: Overestimating gives buffer time
2. **Set realistic constraints**: Over-constraining limits scheduling options
3. **Update task deadlines**: Keep them current for accurate scheduling
4. **Review recommendations**: The AI gets smarter with more data
5. **Try different priorities**: Experiment to find what works best
6. **Monitor workload**: Check the analytics to avoid overloading

## Troubleshooting

### Tasks not scheduling
- Check if constraints leave enough free time
- Reduce total task duration
- Extend deadlines for some tasks
- Add more time slots

### Schedule too packed
- Increase deadline for non-urgent tasks
- Reduce task priority for flexible work
- Add more constraints for actual breaks

### Getting started
- Start with a small number of tasks
- Set realistic time estimates
- Review the generated schedule daily
- Adjust as needed

---

**Built for SWICS Hackathon** 🚀

Made with ❤️ using Streamlit and Python