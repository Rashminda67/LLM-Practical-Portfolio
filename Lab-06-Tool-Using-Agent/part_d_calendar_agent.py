from agent_core import StudentAgent, chat
from desktop_tools import get_date_time, open_calculator
from calendar_tools import today_schedule, create_calendar_event

if __name__ == '__main__':
    chat(StudentAgent([get_date_time,open_calculator,today_schedule,create_calendar_event], memory=True, instructions='Use get_date_time before interpreting relative dates. Ask for missing event title or start/end. Use Asia/Colombo.'))
