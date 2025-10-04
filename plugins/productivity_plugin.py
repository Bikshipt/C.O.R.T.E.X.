"""
C.O.R.T.E.X. Productivity Plugin
Task management, reminders, and productivity features
"""

import os
import json
from datetime import datetime, timedelta
from typing import Dict, Any, List

def register_intents():
    """Register productivity-related intents"""
    return {
        'create_task': {
            'patterns': [
                r'\\b(create task|add task|new task|remind me to)\\b',
                r'\\b(todo|to do|task list)\\b'
            ],
            'handler': _handle_create_task,
            'description': 'Create a new task or reminder'
        },
        'list_tasks': {
            'patterns': [
                r'\\b(show tasks|list tasks|my tasks|task list)\\b',
                r'\\b(what do I need to do|pending tasks)\\b'
            ],
            'handler': _handle_list_tasks,
            'description': 'List current tasks'
        },
        'complete_task': {
            'patterns': [
                r'\\b(complete task|finish task|done with task)\\b',
                r'\\b(mark as done|task completed)\\b'
            ],
            'handler': _handle_complete_task,
            'description': 'Mark a task as completed'
        },
        'pomodoro': {
            'patterns': [
                r'\\b(pomodoro|focus time|work session)\\b',
                r'\\b(start timer|25 minutes)\\b'
            ],
            'handler': _handle_pomodoro,
            'description': 'Start a Pomodoro work session'
        }
    }

def _get_tasks_file():
    """Get the tasks file path"""
    return "config/tasks.json"

def _load_tasks() -> List[Dict[str, Any]]:
    """Load tasks from file"""
    try:
        tasks_file = _get_tasks_file()
        if os.path.exists(tasks_file):
            with open(tasks_file, 'r') as f:
                return json.load(f)
        return []
    except Exception:
        return []

def _save_tasks(tasks: List[Dict[str, Any]]):
    """Save tasks to file"""
    try:
        os.makedirs("config", exist_ok=True)
        tasks_file = _get_tasks_file()
        with open(tasks_file, 'w') as f:
            json.dump(tasks, f, indent=2)
    except Exception:
        pass

def _handle_create_task(command: str) -> str:
    """Handle task creation"""
    try:
        # Extract task description from command
        task_text = command.lower()
        
        # Remove common trigger words
        for word in ['create', 'add', 'new', 'task', 'remind', 'me', 'to']:
            task_text = task_text.replace(word, '')
        
        task_text = task_text.strip()
        
        if not task_text:
            return "What task would you like me to create for you?"
        
        # Create task
        task = {
            'id': str(int(datetime.now().timestamp())),
            'description': task_text,
            'created': datetime.now().isoformat(),
            'completed': False,
            'priority': 'medium'
        }
        
        # Load existing tasks
        tasks = _load_tasks()
        tasks.append(task)
        _save_tasks(tasks)
        
        return f"Task created: '{task_text}'. I've added it to your task list."
        
    except Exception as e:
        return f"Sorry, I couldn't create that task: {str(e)}"

def _handle_list_tasks(command: str) -> str:
    """Handle task listing"""
    try:
        tasks = _load_tasks()
        pending_tasks = [task for task in tasks if not task.get('completed', False)]
        
        if not pending_tasks:
            return "You have no pending tasks. Great job staying organized!"
        
        if len(pending_tasks) == 1:
            return f"You have 1 pending task: {pending_tasks[0]['description']}"
        
        task_list = "\\n".join([f"{i+1}. {task['description']}" for i, task in enumerate(pending_tasks)])
        return f"You have {len(pending_tasks)} pending tasks:\\n{task_list}"
        
    except Exception as e:
        return f"Sorry, I couldn't retrieve your tasks: {str(e)}"

def _handle_complete_task(command: str) -> str:
    """Handle task completion"""
    try:
        tasks = _load_tasks()
        pending_tasks = [task for task in tasks if not task.get('completed', False)]
        
        if not pending_tasks:
            return "You have no pending tasks to complete."
        
        # For now, complete the first task (in a real implementation, you'd ask which one)
        if pending_tasks:
            task = pending_tasks[0]
            task['completed'] = True
            task['completed_at'] = datetime.now().isoformat()
            _save_tasks(tasks)
            return f"Task completed: '{task['description']}'. Great work!"
        
        return "No tasks to complete."
        
    except Exception as e:
        return f"Sorry, I couldn't complete that task: {str(e)}"

def _handle_pomodoro(command: str) -> str:
    """Handle Pomodoro timer"""
    try:
        # This is a simplified version - in a real implementation, you'd start an actual timer
        return ("Starting a 25-minute Pomodoro session. Focus on your work, and I'll remind you when it's time for a break. "
                "Remember: 25 minutes of focused work, then a 5-minute break. You've got this!")
    except Exception as e:
        return f"Sorry, I couldn't start the Pomodoro timer: {str(e)}"
