import os
from pathlib import Path

TOKEN = "8992197599:AAGRUraCgybQ0PQ1tTWdofq_BHgjyA_glXk"
TEACHER_ID = int(os.getenv("TEACHER_ID", "778465110"))
DATA_FILE = Path(__file__).resolve().parent.parent / "bot_state.json"
# Расписание для пробных занятий (например, только определенные часы)
TRIAL_SLOTS = {
    "mon": ["20:00-20:30"],
    "tue": ["18:30-19:00"],
    "thu": ["19:30-20:00"],
    "sat": ["11:00-11:30"],
}

# Расписание для разовых занятий (60 минут)
REGULAR_SLOTS = {
    "tue": ["19:00-20:00"],
    "sat": ["10:00-11:00"],
}

DAY_NAMES = {
    "mon": "Понедельник",
    "tue": "Вторник",
    "thu": "Четверг",
    "sat": "Суббота",
 
}

TIME_SLOTS = REGULAR_SLOTS