"""
Data persistence module for saving and loading timetables
"""

import json
import os
from datetime import datetime
from pathlib import Path
from typing import Dict, List
import pickle


class DataManager:
    """Manages saving and loading schedule data"""
    
    DATA_DIR = Path("timetable_data")
    
    def __init__(self):
        """Initialize data directory"""
        self.DATA_DIR.mkdir(exist_ok=True)
    
    @staticmethod
    def save_schedule(schedule_name: str, tasks: List, constraints: List, schedule: Dict):
        """
        Save a schedule to disk
        
        Args:
            schedule_name: Name for the schedule (becomes filename)
            tasks: List of Task objects
            constraints: List of Constraint objects
            schedule: Generated schedule dictionary
        """
        data_dir = Path("timetable_data")
        data_dir.mkdir(exist_ok=True)
        
        # Create filename
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{data_dir}/{schedule_name}_{timestamp}.pkl"
        
        # Prepare data
        data = {
            'name': schedule_name,
            'created_at': datetime.now().isoformat(),
            'tasks': tasks,
            'constraints': constraints,
            'schedule': schedule
        }
        
        # Save as pickle
        try:
            with open(filename, 'wb') as f:
                pickle.dump(data, f)
            return True, filename
        except Exception as e:
            return False, str(e)
    
    @staticmethod
    def load_schedules() -> List[Dict]:
        """
        Load all saved schedules
        
        Returns:
            List of schedule metadata
        """
        schedules = []
        data_dir = Path("timetable_data")
        
        if not data_dir.exists():
            return schedules
        
        for file in sorted(data_dir.glob("*.pkl"), reverse=True):
            try:
                with open(file, 'rb') as f:
                    data = pickle.load(f)
                    schedules.append({
                        'name': data['name'],
                        'created_at': data['created_at'],
                        'filename': str(file)
                    })
            except Exception as e:
                print(f"Error loading {file}: {e}")
        
        return schedules
    
    @staticmethod
    def load_schedule(filename: str) -> Dict:
        """
        Load a specific schedule
        
        Args:
            filename: Path to the schedule file
            
        Returns:
            Schedule data dictionary
        """
        try:
            with open(filename, 'rb') as f:
                return pickle.load(f)
        except Exception as e:
            print(f"Error loading schedule: {e}")
            return None
    
    @staticmethod
    def delete_schedule(filename: str) -> bool:
        """
        Delete a saved schedule
        
        Args:
            filename: Path to the schedule file
            
        Returns:
            True if successful, False otherwise
        """
        try:
            if os.path.exists(filename):
                os.remove(filename)
                return True
        except Exception as e:
            print(f"Error deleting schedule: {e}")
        return False
    
    @staticmethod
    def export_to_csv(schedule: Dict, filename: str = "timetable.csv") -> bool:
        """
        Export schedule to CSV format
        
        Args:
            schedule: Generated schedule dictionary
            filename: Output CSV filename
            
        Returns:
            True if successful, False otherwise
        """
        try:
            import csv
            
            with open(filename, 'w', newline='') as f:
                writer = csv.writer(f)
                writer.writerow(['Date', 'Start Time', 'End Time', 'Task', 'Category', 'Duration'])
                
                for date, items in sorted(schedule.items()):
                    for item in items:
                        if item.get('task'):
                            task = item['task']
                            writer.writerow([
                                date.strftime("%Y-%m-%d"),
                                f"{int(item['start_time']):02d}:{int((item['start_time'] % 1) * 60):02d}",
                                f"{int(item['end_time']):02d}:{int((item['end_time'] % 1) * 60):02d}",
                                task.name,
                                task.category,
                                f"{task.duration}h"
                            ])
            
            return True
        except Exception as e:
            print(f"Error exporting to CSV: {e}")
            return False
    
    @staticmethod
    def export_to_json(schedule: Dict, filename: str = "timetable.json") -> bool:
        """
        Export schedule to JSON format
        
        Args:
            schedule: Generated schedule dictionary
            filename: Output JSON filename
            
        Returns:
            True if successful, False otherwise
        """
        try:
            export_data = {}
            
            for date, items in schedule.items():
                date_str = date.strftime("%Y-%m-%d")
                export_data[date_str] = []
                
                for item in items:
                    if item.get('task'):
                        task = item['task']
                        export_data[date_str].append({
                            'start_time': item['start_time'],
                            'end_time': item['end_time'],
                            'task_name': task.name,
                            'category': task.category,
                            'duration': task.duration,
                            'priority': task.priority
                        })
            
            with open(filename, 'w') as f:
                json.dump(export_data, f, indent=2)
            
            return True
        except Exception as e:
            print(f"Error exporting to JSON: {e}")
            return False
