"""
Demo script showing the Smart Timetable Maker in action
Run this to see the scheduler algorithm work without the web interface
"""

from datetime import datetime, timedelta
from scheduler import TimetableScheduler, Task, Constraint


def main():
    print("=" * 70)
    print("🎓 Smart Timetable Maker - Algorithm Demo")
    print("=" * 70)
    print()
    
    # Set up constraints
    print("📋 Setting up constraints...")
    constraints = [
        Constraint("School", 9, 15, ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]),
        Constraint("Lunch", 12, 13, ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]),
        Constraint("Sleep", 23, 7, ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]),
        Constraint("Dinner", 18, 19, ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]),
    ]
    print(f"✅ Added {len(constraints)} constraints")
    print()
    
    # Create scheduler
    scheduler = TimetableScheduler(constraints)
    
    # Add tasks with different priorities and deadlines
    print("📝 Adding tasks...")
    today = datetime.now()
    
    tasks = [
        Task(
            name="Math Homework",
            duration=2.5,
            priority=0.9,  # High
            category="Study",
            deadline=today + timedelta(days=3)
        ),
        Task(
            name="Science Project Report",
            duration=4.0,
            priority=0.85,  # High
            category="Work",
            deadline=today + timedelta(days=5)
        ),
        Task(
            name="Read Chapter 5",
            duration=1.5,
            priority=0.5,  # Medium
            category="Study",
            deadline=today + timedelta(days=7)
        ),
        Task(
            name="Exercise",
            duration=1.0,
            priority=0.6,  # Medium
            category="Exercise",
            deadline=today + timedelta(days=2)
        ),
        Task(
            name="Laundry",
            duration=2.0,
            priority=0.3,  # Low
            category="Chores",
            deadline=today + timedelta(days=10)
        ),
    ]
    
    for task in tasks:
        scheduler.add_task(task)
        days_left = (task.deadline - today).days
        print(f"  ✓ {task.name:25} | {task.duration}h | Due in {days_left} days | Priority: {['Low', 'Medium', 'High'][int(task.priority * 2)]}")
    
    print(f"✅ Added {len(tasks)} tasks")
    print()
    
    # Generate schedule
    print("🔄 Generating intelligent schedule for next 7 days...")
    schedule = scheduler.generate_schedule(start_date=today, num_days=7)
    print("✅ Schedule generated!")
    print()
    
    # Display schedule
    print("=" * 70)
    print("📅 YOUR SMART TIMETABLE")
    print("=" * 70)
    print()
    
    for date in sorted(schedule.keys()):
        day_name = date.strftime("%A, %B %d, %Y")
        print(f"\n{day_name}")
        print("-" * 70)
        
        items = schedule[date]
        if items:
            work_hours = 0
            for item in items:
                start = int(item['start_time'])
                end = int(item['end_time'])
                duration = item['end_time'] - item['start_time']
                
                if item.get('task'):
                    task = item['task']
                    work_hours += duration
                    print(f"  {start:02d}:{int((item['start_time'] % 1)*60):02d} - {end:02d}:{int((item['end_time'] % 1)*60):02d}  │  {task.name:25}  │  {task.category:10}  │  {duration:.1f}h")
                elif item.get('type') == 'constraint':
                    print(f"  {start:02d}:{int((item['start_time'] % 1)*60):02d} - {end:02d}:{int((item['end_time'] % 1)*60):02d}  │  [CONSTRAINT: {item['name']}]")
            
            print(f"\n  📊 Work hours: {work_hours:.1f}h | Free time: {24 - work_hours - 8:.1f}h (excluding sleep)")
        else:
            print("  (No tasks scheduled)")
    
    print()
    print("=" * 70)
    print("📊 SCHEDULING ANALYSIS")
    print("=" * 70)
    print()
    
    # Show task priority scoring
    print("Task Priority Scoring:")
    print("-" * 70)
    for task in sorted(tasks, key=lambda t: scheduler.calculate_task_score(t, 7), reverse=True):
        score = scheduler.calculate_task_score(task, 7)
        days_until = (task.deadline - today).days
        urgency = "🔴 URGENT" if days_until <= 2 else "🟡 SOON" if days_until <= 5 else "🟢 NORMAL"
        print(f"  {task.name:25} │ Score: {score:0.2f} │ Days left: {days_until:2d} │ {urgency}")
    
    print()
    print("=" * 70)
    print("💡 SMART PREDICTIONS")
    print("=" * 70)
    print()
    
    # Show suggestions
    suggestions = scheduler.suggest_next_tasks(num_suggestions=3)
    print("Recommended tasks to do next:")
    for i, suggestion in enumerate(suggestions, 1):
        task = suggestion['task']
        score = suggestion['score']
        urgency = suggestion['urgency']
        days = suggestion['days_until_deadline']
        print(f"  {i}. {task.name}")
        print(f"     → Priority Score: {score:.2f}")
        print(f"     → Urgency: {urgency} ({days} days until deadline)")
        print(f"     → Duration: {task.duration}h")
        print()
    
    # Category insights
    print("=" * 70)
    print("📈 CATEGORY INSIGHTS")
    print("=" * 70)
    print()
    
    categories = {}
    for task in tasks:
        if task.category not in categories:
            categories[task.category] = {'count': 0, 'hours': 0}
        categories[task.category]['count'] += 1
        categories[task.category]['hours'] += task.duration
    
    for category, data in sorted(categories.items(), key=lambda x: x[1]['hours'], reverse=True):
        print(f"  {category:15} │ {data['count']} task(s) │ {data['hours']:0.1f} hours total")
    
    print()
    print("=" * 70)
    print("✅ Demo complete! Try the web app with: streamlit run app.py")
    print("=" * 70)


if __name__ == "__main__":
    main()
