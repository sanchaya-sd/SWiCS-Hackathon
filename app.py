import streamlit as st
import pandas as pd
from datetime import datetime, timedelta
import json
import os
from scheduler import TimetableScheduler, Task, Constraint


def priority_to_weight(priority_str):
    """Convert priority string to weight (0-1)"""
    weights = {"Low": 0.25, "Medium": 0.5, "High": 0.85}
    return weights.get(priority_str, 0.5)


def create_timeline_html(day_schedule, date):
    """Create an HTML timeline visualization"""
    html = """
    <div style="width: 100%; height: 400px; background-color: #f0f2f6; border-radius: 10px; padding: 20px; overflow-y: auto;">
    """
    
    for hour in range(24):
        items_in_hour = [item for item in day_schedule 
                        if int(item['start_time']) == hour]
        
        hour_str = f"{hour:02d}:00"
        
        if items_in_hour:
            for item in items_in_hour:
                task = item.get('task')
                if task:
                    color_map = {
                        "Work": "#FF6B6B",
                        "Study": "#4ECDC4",
                        "Exercise": "#95E1D3",
                        "Personal": "#FFE66D",
                        "Chores": "#A8E6CF",
                        "Other": "#C7CEEA"
                    }
                    color = color_map.get(task.category, "#D3D3D3")
                    
                    html += f"""
                    <div style="margin-bottom: 10px; background-color: {color}; 
                                border-left: 4px solid #333; padding: 10px; border-radius: 5px;">
                        <strong>{hour_str} - {int(item['end_time']):02d}:00</strong><br>
                        <span style="font-size: 14px;">{task.name} ({task.category})</span>
                    </div>
                    """
        else:
            html += f"""
            <div style="margin-bottom: 10px; background-color: #ffffff; 
                        border-left: 4px solid #ccc; padding: 10px; border-radius: 5px; color: #999;">
                {hour_str} - Free Time
            </div>
            """
    
    html += "</div>"
    return html


# Set page config
st.set_page_config(page_title="Smart Timetable Maker", layout="wide")

# Custom CSS
st.markdown("""
    <style>
    .main {
        padding: 20px;
    }
    .stTabs [data-baseweb="tab-list"] button {
        font-size: 16px;
        padding: 10px 20px;
    }
    </style>
    """, unsafe_allow_html=True)

st.title("📅 Smart Timetable Maker")
st.write("Automatically schedule your tasks based on your constraints and preferences!")

# Initialize session state
if 'tasks' not in st.session_state:
    st.session_state.tasks = []
if 'constraints' not in st.session_state:
    st.session_state.constraints = [
        Constraint("School", 9, 15, ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]),
        Constraint("Lunch", 12, 13, ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]),
    ]
if 'scheduler' not in st.session_state:
    st.session_state.scheduler = TimetableScheduler(st.session_state.constraints)

# Create tabs
tab1, tab2, tab3, tab4, tab5 = st.tabs(["📝 Add Tasks", "⚙️ Set Constraints", "📅 7-Day Calendar", "📊 Analytics", "📸 Import from Image"])

# TAB 1: Add Tasks
with tab1:
    st.header("Add Tasks to Your To-Do List")
    
    col1, col2 = st.columns(2)
    
    with col1:
        task_name = st.text_input("Task Name", placeholder="e.g., Math Homework")
        task_duration = st.number_input("Duration (hours)", min_value=0.5, max_value=24.0, step=0.5, value=1.0)
        task_priority = st.selectbox("Priority", ["High", "Medium", "Low"], index=1)
        
    with col2:
        task_category = st.selectbox("Category", ["Work", "Study", "Exercise", "Personal", "Chores", "Other"])
        deadline_days = st.number_input("Days until deadline", min_value=0, max_value=30, value=7)
        deadline = datetime.now() + timedelta(days=deadline_days)
        st.write(f"Deadline: {deadline.strftime('%A, %b %d')}")
    
    if st.button("➕ Add Task", width='stretch'):
        new_task = Task(
            name=task_name,
            duration=task_duration,
            priority=priority_to_weight(task_priority),
            category=task_category,
            deadline=deadline
        )
        st.session_state.tasks.append(new_task)
        st.session_state.scheduler.add_task(new_task)
        st.success(f"✅ Task '{task_name}' added!")
        st.rerun()
    
    # Display current tasks
    if st.session_state.tasks:
        st.markdown("---")
        st.subheader("Your Current Tasks")
        
        task_df = pd.DataFrame([
            {
                "Task": t.name,
                "Category": t.category,
                "Duration": f"{t.duration}h",
                "Priority": ["Low", "Medium", "High"][int(t.priority * 2)],
                "Deadline": t.deadline.strftime("%a, %b %d")
            }
            for t in st.session_state.tasks
        ])
        
        st.dataframe(task_df, width='stretch')
        
        if st.button("🗑️ Clear All Tasks"):
            st.session_state.tasks = []
            st.session_state.scheduler = TimetableScheduler(st.session_state.constraints)
            st.rerun()


# TAB 2: Set Constraints
with tab2:
    st.header("Set Your Time Constraints")
    st.write("Define when you're busy, free, eating, or in school.")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        constraint_name = st.text_input("Activity Name", placeholder="e.g., School, Lunch, Sleep")
    
    with col2:
        start_time = st.number_input("Start Hour (24h format)", min_value=0, max_value=23, value=9)
    
    with col3:
        end_time = st.number_input("End Hour (24h format)", min_value=0, max_value=24, value=15)
    
    with col4:
        days = st.multiselect(
            "Days",
            ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"],
            default=["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
        )
    
    if st.button("➕ Add Constraint", width='stretch'):
        if constraint_name and days and start_time < end_time:
            new_constraint = Constraint(constraint_name, start_time, end_time, days)
            st.session_state.constraints.append(new_constraint)
            st.session_state.scheduler = TimetableScheduler(st.session_state.constraints)
            st.success(f"✅ Constraint '{constraint_name}' added!")
            st.rerun()
        else:
            st.error("Please fill in all fields correctly (start time must be before end time)")
    
    # Display current constraints
    if st.session_state.constraints:
        st.markdown("---")
        st.subheader("Your Current Constraints")
        
        for i, constraint in enumerate(st.session_state.constraints):
            col1, col2, col3 = st.columns([2, 3, 1])
            
            with col1:
                st.write(f"**{constraint.name}**")
            with col2:
                st.write(f"{constraint.start_hour:02d}:00 - {constraint.end_hour:02d}:00")
                st.write(f"📅 {', '.join(constraint.days)}")
            with col3:
                if st.button("❌", key=f"del_constraint_{i}"):
                    st.session_state.constraints.pop(i)
                    st.session_state.scheduler = TimetableScheduler(st.session_state.constraints)
                    st.rerun()


# TAB 3: 7-Day Calendar
with tab3:
    st.header("📅 7-Day Calendar")
    
    if not st.session_state.tasks:
        st.info("ℹ️ Add tasks first, then generate your schedule!")
    else:
        # Generate timetable
        schedule = st.session_state.scheduler.generate_schedule(
            start_date=datetime.now(),
            num_days=7
        )
        
        col1, col2, col3 = st.columns([2, 1, 1])
        with col1:
            pass
        with col2:
            if st.button("🔄 Regenerate", width='stretch'):
                st.rerun()
        with col3:
            if st.button("📥 Export CSV", width='stretch'):
                from data_manager import DataManager
                csv_file = "timetable.csv"
                DataManager.export_to_csv(schedule, csv_file)
                st.success(f"✅ Exported to {csv_file}")
        
        st.markdown("---")
        
        # Create 7-day calendar using top-level columns
        days_sorted = sorted(schedule.keys())
        
        # Header row with day names
        cols = st.columns(7, gap="small")
        for col, day in zip(cols, days_sorted):
            with col:
                st.markdown(f"### {day.strftime('%a').upper()}\n### {day.strftime('%b %d')}", 
                           help=day.strftime('%A, %B %d, %Y'))
        
        st.markdown("")  # Spacer
        
        # Calendar grid using containers
        for day_idx in range(7):
            if day_idx == 0:
                cols = st.columns(7, gap="small")
            
            day = days_sorted[day_idx]
            items = schedule[day]
            
            with cols[day_idx]:
                # Create day container
                with st.container(border=True):
                    # Separate tasks and constraints
                    tasks_list = [i for i in items if i.get('task')]
                    constraints_list = [i for i in items if i.get('type') == 'constraint']
                    
                    # Show constraints first
                    for constraint in constraints_list:
                        start_h = int(constraint['start_time'])
                        end_h = int(constraint['end_time'])
                        start_m = int((constraint['start_time'] % 1) * 60)
                        end_m = int((constraint['end_time'] % 1) * 60)
                        
                        st.markdown(f"""
                        <div style="background-color: #FFE5CC; border-left: 4px solid #FF9966; padding: 8px; margin-bottom: 8px; border-radius: 4px;">
                        <strong style="color: #666;">{constraint['name']}</strong><br>
                        <small style="color: #999;">{start_h:02d}:{start_m:02d} - {end_h:02d}:{end_m:02d}</small>
                        </div>
                        """, unsafe_allow_html=True)
                    
                    # Show tasks
                    for item in tasks_list:
                        task = item['task']
                        start_h = int(item['start_time'])
                        start_m = int((item['start_time'] % 1) * 60)
                        end_h = int(item['end_time'])
                        end_m = int((item['end_time'] % 1) * 60)
                        
                        # Color mapping
                        color_map = {
                            "Work": "#FFE0E0",
                            "Study": "#E0F7F6",
                            "Exercise": "#E0FAF5",
                            "Personal": "#FFFAED",
                            "Chores": "#E8F9F5",
                            "Other": "#F5F5F5"
                        }
                        border_map = {
                            "Work": "#FF6B6B",
                            "Study": "#4ECDC4",
                            "Exercise": "#95E1D3",
                            "Personal": "#FFE66D",
                            "Chores": "#A8E6CF",
                            "Other": "#999"
                        }
                        
                        bg_color = color_map.get(task.category, "#F5F5F5")
                        border_color = border_map.get(task.category, "#999")
                        
                        st.markdown(f"""
                        <div style="background-color: {bg_color}; border-left: 4px solid {border_color}; padding: 8px; margin-bottom: 8px; border-radius: 4px;">
                        <strong>{task.name}</strong><br>
                        <small style="color: #666;">{start_h:02d}:{start_m:02d} - {end_h:02d}:{end_m:02d}</small><br>
                        <small style="color: #999;">{task.category} ({task.duration}h)</small>
                        </div>
                        """, unsafe_allow_html=True)
                    
                    # Show free day message
                    if not tasks_list and not constraints_list:
                        st.markdown("""
                        <div style="text-align: center; color: #ccc; padding: 100px 10px;">
                        <h4>🎉 Free Day</h4>
                        </div>
                        """, unsafe_allow_html=True)
        
        # Summary statistics
        st.markdown("---")
        st.subheader("📊 Weekly Stats")
        
        col1, col2, col3, col4 = st.columns(4)
        
        total_work = 0
        total_tasks = 0
        for day, items in schedule.items():
            for item in items:
                if item.get('task'):
                    total_work += item['end_time'] - item['start_time']
                    total_tasks += 1
        
        with col1:
            st.metric("Total Tasks", total_tasks)
        with col2:
            st.metric("Total Work", f"{total_work:.1f}h")
        with col3:
            avg_per_day = total_work / 7
            st.metric("Avg per Day", f"{avg_per_day:.1f}h")
        with col4:
            busiest = max([sum(i['end_time'] - i['start_time'] for i in schedule[d] if i.get('task')) for d in schedule.keys()])
            st.metric("Busiest Day", f"{busiest:.1f}h")
        
        # Detailed daily breakdown
        st.markdown("---")
        st.subheader("📋 Daily Breakdown")
        
        breakdown_data = []
        for day in days_sorted:
            items = schedule[day]
            work_hours = sum(item['end_time'] - item['start_time'] for item in items if item.get('task'))
            task_count = len([i for i in items if i.get('task')])
            breakdown_data.append({
                "Day": day.strftime("%A, %b %d"),
                "Tasks": task_count,
                "Work Hours": f"{work_hours:.1f}h",
                "Free Time": f"{max(0, 24 - work_hours - 8):.1f}h"
            })
        
        st.dataframe(pd.DataFrame(breakdown_data), width='stretch')


# TAB 4: Analytics
with tab4:
    st.header("📊 Task Analytics & Predictions")
    
    if not st.session_state.tasks:
        st.warning("⚠️ Add tasks to see analytics!")
    else:
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("Total Tasks", len(st.session_state.tasks))
        
        with col2:
            total_hours = sum(t.duration for t in st.session_state.tasks)
            st.metric("Total Work Hours", f"{total_hours:.1f}h")
        
        with col3:
            high_priority = len([t for t in st.session_state.tasks if t.priority > 0.66])
            st.metric("High Priority Tasks", high_priority)
        
        st.markdown("---")
        
        # Tasks by category
        st.subheader("Tasks by Category")
        category_counts = {}
        for task in st.session_state.tasks:
            category_counts[task.category] = category_counts.get(task.category, 0) + 1
        
        if category_counts:
            category_df = pd.DataFrame(list(category_counts.items()), columns=["Category", "Count"])
            st.bar_chart(category_df.set_index("Category"))
        
        # Distribution by priority
        st.subheader("Distribution by Priority")
        priority_counts = {
            "High": len([t for t in st.session_state.tasks if t.priority > 0.66]),
            "Medium": len([t for t in st.session_state.tasks if 0.33 <= t.priority <= 0.66]),
            "Low": len([t for t in st.session_state.tasks if t.priority < 0.33])
        }
        
        priority_df = pd.DataFrame(list(priority_counts.items()), columns=["Priority", "Count"])
        st.bar_chart(priority_df.set_index("Priority"))
        
        # Smart predictions
        st.subheader("🔮 Smart Predictions")
        st.info("""
        The scheduler analyzes your task patterns and predicts:
        - Best times to schedule specific categories
        - Optimal task sequencing based on deadlines
        - Personalized time estimates based on complexity
        """)


# TAB 5: Import from Image
with tab5:
    st.header("📸 Import Tasks from Image")
    st.write("Upload an image of a timetable or to-do list, and we'll extract the tasks automatically!")
    
    st.markdown("---")
    
    # Upload image
    uploaded_file = st.file_uploader("Choose an image...", type=["jpg", "jpeg", "png", "bmp", "gif"])
    
    if uploaded_file is not None:
        from PIL import Image
        import pytesseract
        
        try:
            # Load and display image
            image = Image.open(uploaded_file)
            col1, col2 = st.columns([1, 1])
            
            with col1:
                st.subheader("Uploaded Image")
                st.image(image, use_container_width=True)
            
            with col2:
                st.subheader("Extracted Text")
                
                # Extract text using OCR
                st.info("🔄 Extracting text from image...")
                try:
                    extracted_text = pytesseract.image_to_string(image)
                    
                    if extracted_text.strip():
                        st.text_area("Extracted Content", extracted_text, height=250, disabled=True)
                        
                        st.markdown("---")
                        st.subheader("📝 Add Extracted Tasks")
                        
                        # Parse and suggest tasks
                        lines = [line.strip() for line in extracted_text.split('\n') if line.strip()]
                        
                        st.write(f"Found {len(lines)} lines of text. Select which ones are tasks:")
                        
                        task_candidates = []
                        for i, line in enumerate(lines[:20]):  # Limit to first 20 lines
                            col1, col2 = st.columns([3, 1])
                            with col1:
                                st.write(f"• {line[:80]}")
                            with col2:
                                if st.checkbox("Add", key=f"task_{i}"):
                                    task_candidates.append(line)
                        
                        if task_candidates:
                            st.markdown("---")
                            st.subheader("Configure Tasks")
                            
                            for i, task_text in enumerate(task_candidates):
                                with st.expander(f"Task {i+1}: {task_text[:50]}..."):
                                    col1, col2 = st.columns(2)
                                    
                                    with col1:
                                        task_name = st.text_input(
                                            "Task Name",
                                            value=task_text[:50],
                                            key=f"name_{i}"
                                        )
                                        duration = st.number_input(
                                            "Duration (hours)",
                                            min_value=0.5,
                                            max_value=24.0,
                                            step=0.5,
                                            value=1.0,
                                            key=f"dur_{i}"
                                        )
                                    
                                    with col2:
                                        category = st.selectbox(
                                            "Category",
                                            ["Work", "Study", "Exercise", "Personal", "Chores", "Other"],
                                            key=f"cat_{i}"
                                        )
                                        priority = st.selectbox(
                                            "Priority",
                                            ["High", "Medium", "Low"],
                                            index=1,
                                            key=f"pri_{i}"
                                        )
                            
                            if st.button("✅ Add All Tasks from Image", width='stretch'):
                                for i, task_text in enumerate(task_candidates):
                                    task_name = st.session_state.get(f"name_{i}", task_text[:50])
                                    task_duration = st.session_state.get(f"dur_{i}", 1.0)
                                    task_category = st.session_state.get(f"cat_{i}", "Study")
                                    task_priority = st.session_state.get(f"pri_{i}", "Medium")
                                    
                                    new_task = Task(
                                        name=task_name,
                                        duration=task_duration,
                                        priority=priority_to_weight(task_priority),
                                        category=task_category,
                                        deadline=datetime.now() + timedelta(days=7)
                                    )
                                    st.session_state.tasks.append(new_task)
                                    st.session_state.scheduler.add_task(new_task)
                                
                                st.success(f"✅ Added {len(task_candidates)} tasks from image!")
                                st.rerun()
                    else:
                        st.warning("⚠️ No text found in image. Try a clearer image.")
                
                except Exception as e:
                    error_msg = str(e).lower()
                    if "tesseract" in error_msg or "not installed" in error_msg:
                        st.warning("⚠️ Tesseract OCR not installed")
                        st.markdown("""
                        **OCR is not available**, but you can still manual enter the tasks!
                        
                        To enable OCR:
                        1. Install Tesseract from: [https://github.com/UB-Mannheim/tesseract/wiki](https://github.com/UB-Mannheim/tesseract/wiki)
                        2. See [OCR_SETUP.md](OCR_SETUP.md) for detailed instructions
                        
                        Or use the **📝 Add Tasks** tab to manually enter tasks.
                        """)
                    else:
                        st.error(f"❌ Error extracting text: {str(e)}")
                        st.info("💡 Try a clearer image or see OCR_SETUP.md for troubleshooting.")
        
        except Exception as e:
            st.error(f"Error processing image: {str(e)}")
    
    else:
        st.info("""
        📸 **How to use:**
        1. Take a clear photo of your timetable or to-do list
        2. Upload the image (JPG, PNG, etc.)
        3. We'll extract the text automatically using OCR
        4. Review and customize the tasks
        5. Click "Add All Tasks" to import them
        
        **Tips for best results:**
        - Use good lighting
        - Keep text clear and readable
        - Photos of printed timetables work best
        - Handwritten text may not extract perfectly
        
        **No OCR available?** 
        Use the **📝 Add Tasks** tab to manually enter your tasks instead!
        """)
        
        st.markdown("---")
        st.subheader("🔧 Optional: Enable OCR")
        
        with st.expander("Install Tesseract OCR (optional)"):
            st.markdown("""
            If you want automatic text extraction from images, install Tesseract:
            
            **Windows:**
            ```
            Download from: https://github.com/UB-Mannheim/tesseract/wiki
            Run installer with default settings
            See OCR_SETUP.md for detailed steps
            ```
            
            **macOS:**
            ```bash
            brew install tesseract
            ```
            
            **Linux:**
            ```bash
            sudo apt-get install tesseract-ocr
            ```
            
            See [OCR_SETUP.md](OCR_SETUP.md) for more details.
            """)


if __name__ == "__main__":
    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; color: #666; font-size: 12px; margin-top: 20px;">
    💡 Tip: The scheduler adapts your timetable automatically when you add new tasks!
    </div>
    """, unsafe_allow_html=True)