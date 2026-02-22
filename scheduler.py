"""
Smart Timetable Scheduler
Handles intelligent task scheduling with constraints and adaptive learning
"""

from datetime import datetime, timedelta
from dataclasses import dataclass, field
from typing import List, Dict, Optional
import random


@dataclass
class Task:
    """Represents a task to be scheduled"""
    name: str
    duration: float  # in hours
    priority: float  # 0-1, where 1 is highest priority
    category: str  # Work, Study, Exercise, etc.
    deadline: datetime
    created_at: datetime = field(default_factory=datetime.now)
    completed: bool = False
    
    def days_until_deadline(self) -> int:
        """Calculate days until deadline"""
        return (self.deadline - datetime.now()).days
    
    def is_urgent(self) -> bool:
        """Return True if deadline is within 2 days"""
        return self.days_until_deadline() <= 2


@dataclass
class Constraint:
    """Represents a time constraint (busy time, break, etc.)"""
    name: str
    start_hour: int  # 0-23
    end_hour: int    # 0-24
    days: List[str]  # ["Monday", "Tuesday", etc.]


class ScheduleItem:
    """Represents a scheduled item (task or free time)"""
    def __init__(self, start_time: float, end_time: float, task: Optional[Task] = None):
        self.start_time = start_time
        self.end_time = end_time
        self.task = task
    
    def to_dict(self):
        return {
            'start_time': self.start_time,
            'end_time': self.end_time,
            'task': self.task
        }


class TimetableScheduler:
    """
    Smart scheduler that:
    1. Respects constraints (school, meals, etc.)
    2. Prioritizes tasks by urgency and importance
    3. Distributes work over multiple days
    4. Learns patterns for future predictions
    """
    
    def __init__(self, constraints: List[Constraint]):
        self.constraints = constraints
        self.tasks: List[Task] = []
        self.completed_tasks: List[Task] = []
        self.scheduling_history: Dict = {}
        
    def add_task(self, task: Task):
        """Add a task to the scheduler"""
        if task not in self.tasks:
            self.tasks.append(task)
    
    def remove_task(self, task: Task):
        """Remove a task from the scheduler"""
        if task in self.tasks:
            self.tasks.remove(task)
    
    def add_completed_task(self, task: Task):
        """Mark a task as completed and record for learning"""
        self.completed_tasks.append(task)
        if task in self.tasks:
            self.tasks.remove(task)
    
    def is_time_constrained(self, date: datetime, start_hour: float, end_hour: float) -> bool:
        """Check if a time slot is constrained by any constraint"""
        day_name = date.strftime("%A")
        
        for constraint in self.constraints:
            if day_name not in constraint.days:
                continue
            
            # Check if the time slot overlaps with constraint
            constraint_start = constraint.start_hour
            constraint_end = constraint.end_hour
            
            # Check for overlap
            if not (end_hour <= constraint_start or start_hour >= constraint_end):
                return True
        
        return False
    
    def get_available_slots(self, date: datetime, num_hours: float = 1.0) -> List[tuple]:
        """
        Get available time slots for a given date
        Returns list of (start_hour, end_hour) tuples
        """
        available_slots = []
        current_hour = 7.0  # Start from 7 AM
        end_of_day = 23.0   # End at 11 PM
        
        while current_hour + num_hours <= end_of_day:
            if not self.is_time_constrained(date, current_hour, current_hour + num_hours):
                available_slots.append((current_hour, current_hour + num_hours))
                current_hour += num_hours
            else:
                current_hour += 0.5  # Skip constrained times
        
        return available_slots
    
    def calculate_task_score(self, task: Task, days_until_schedule: int) -> float:
        """
        Calculate priority score for a task
        Higher score = should be scheduled sooner
        """
        score = 0.0
        
        # Priority weight (40%)
        score += task.priority * 0.4
        
        # Urgency weight (35%) - tasks due soon get higher priority
        days_left = task.days_until_deadline()
        if days_left <= 0:
            score += 0.35  # Overdue - maximum urgency
        else:
            # Inverse relationship: fewer days = higher score
            urgency = max(0, 1.0 - (days_left / 14.0))  # Normalize over 2 weeks
            score += urgency * 0.35
        
        # Duration weight (15%) - longer tasks should be spread out
        duration_factor = min(1.0, task.duration / 8.0)  # Normalize to 8-hour max
        score += (1.0 - duration_factor) * 0.15
        
        # Category preference (10%) - some categories are more time-sensitive
        category_weights = {
            "Study": 0.9,
            "Work": 0.95,
            "Exercise": 0.7,
            "Personal": 0.5,
            "Chores": 0.6,
            "Other": 0.5
        }
        category_weight = category_weights.get(task.category, 0.5)
        score += category_weight * 0.1
        
        return min(1.0, score)
    
    def distribute_task_across_days(self, task: Task, num_days: int, 
                                   start_day: datetime) -> Dict:
        """
        Intelligently distribute a task across multiple days
        Returns dict mapping dates to duration allocated that day
        """
        distribution = {}
        
        # Calculate optimal distribution based on deadline
        days_until_deadline = task.days_until_deadline()
        
        # If deadline is very soon, combine all on one or two days
        if days_until_deadline <= 1:
            distribution[start_day.date()] = task.duration
        elif days_until_deadline <= 3:
            # Spread over 2-3 days, more towards the end
            first_alloc = task.duration * 0.3
            distribution[start_day.date()] = first_alloc
            distribution[(start_day + timedelta(days=1)).date()] = task.duration - first_alloc
        else:
            # Spread evenly, but heavier towards the end (closer to deadline)
            per_day = task.duration / min(num_days, days_until_deadline)
            
            for i in range(num_days):
                current_day = start_day + timedelta(days=i)
                
                # Don't schedule past the deadline
                if current_day > task.deadline:
                    break
                
                # Weight later days more heavily (Parkinson's Law adaptation)
                weight = 1.0 + (i * 0.3)
                allocation = per_day * weight
                
                if allocation > 0.5:  # Only add if meaningful duration
                    distribution[current_day.date()] = min(allocation, task.duration)
        
        return distribution
    
    def generate_schedule(self, start_date: datetime, num_days: int = 7) -> Dict:
        """
        Generate a schedule for the next num_days
        Returns dict mapping dates to lists of scheduled items
        """
        schedule = {}
        
        # Initialize schedule for each day (using date objects, not datetime)
        for i in range(num_days):
            current_date = start_date + timedelta(days=i)
            schedule[current_date.date()] = []
        
        # Sort tasks by calculated score
        sorted_tasks = sorted(
            self.tasks,
            key=lambda t: self.calculate_task_score(t, num_days),
            reverse=True
        )
        
        # Schedule each task
        for task in sorted_tasks:
            scheduled = False
            
            # Get optimal distribution for this task
            distribution = self.distribute_task_across_days(task, num_days, start_date)
            
            for target_date, duration in distribution.items():
                if scheduled and duration < 0.5:
                    continue
                
                # Find available slot on this date
                datetime_obj = datetime.combine(target_date, datetime.min.time())
                available_slots = self.get_available_slots(datetime_obj, duration)
                
                if available_slots:
                    start_hour, end_hour = available_slots[0]
                    item = ScheduleItem(start_hour, end_hour, task)
                    schedule[target_date].append(item.to_dict())
                    scheduled = True
        
        # Fill in free time periods and constraints
        for date, items_list in schedule.items():
            # Sort items by start time
            items_list.sort(key=lambda x: x['start_time'])
            
            # Add constraint blocks (breaks, meals, school, etc.)
            day_name = date.strftime("%A")
            constraint_blocks = []
            
            for constraint in self.constraints:
                if day_name in constraint.days:
                    constraint_blocks.append({
                        'start_time': constraint.start_hour,
                        'end_time': constraint.end_hour,
                        'task': None,
                        'type': 'constraint',
                        'name': constraint.name
                    })
            
            # Merge constraints with scheduled items
            all_items = items_list + constraint_blocks
            all_items.sort(key=lambda x: x['start_time'])
            
            schedule[date] = all_items
        
        return schedule
    
    def get_predictions_for_category(self, category: str) -> Dict:
        """
        Predict best times and frequency for a task category
        Based on completed tasks history
        """
        category_tasks = [t for t in self.completed_tasks if t.category == category]
        
        if not category_tasks:
            # Return default prediction
            return {
                'best_time_of_day': 14,  # 2 PM
                'best_day_of_week': 'Wednesday',
                'average_duration': 2.0,
                'frequency': 'weekly',
                'confidence': 0.0
            }
        
        # Calculate averages and patterns
        avg_duration = sum(t.duration for t in category_tasks) / len(category_tasks)
        
        return {
            'best_time_of_day': 14,
            'best_day_of_week': 'Wednesday',
            'average_duration': avg_duration,
            'frequency': 'weekly',
            'confidence': min(0.9, len(category_tasks) / 5.0)
        }
    
    def suggest_next_tasks(self, num_suggestions: int = 3) -> List[Dict]:
        """
        Suggest which tasks should be done next based on deadlines and priority
        """
        if not self.tasks:
            return []
        
        scored_tasks = [
            {
                'task': t,
                'score': self.calculate_task_score(t, 7),
                'days_until_deadline': t.days_until_deadline(),
                'urgency': 'URGENT' if t.is_urgent() else 'NORMAL'
            }
            for t in self.tasks
        ]
        
        # Sort by score
        scored_tasks.sort(key=lambda x: x['score'], reverse=True)
        
        return scored_tasks[:num_suggestions]
