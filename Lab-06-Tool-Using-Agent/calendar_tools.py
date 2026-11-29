from datetime import datetime, timedelta, time
from zoneinfo import ZoneInfo
from pathlib import Path
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from langchain_core.tools import tool
BASE = Path(__file__).resolve().parent
SCOPES = ['https://www.googleapis.com/auth/calendar.events']
TZ = ZoneInfo('Asia/Colombo')

def service():
    token = BASE / 'token.json'
    creds = Credentials.from_authorized_user_file(str(token), SCOPES) if token.exists() else None
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            creds = InstalledAppFlow.from_client_secrets_file(str(BASE / 'credentials.json'), SCOPES).run_local_server(port=0)
        token.write_text(creds.to_json(), encoding='utf-8')
    return build('calendar', 'v3', credentials=creds)

def get_events(start,end):
    api = service().events()
    args = dict(calendarId='primary', timeMin=start.isoformat(), timeMax=end.isoformat(), singleEvents=True, orderBy='startTime')
    items=[]
    while True:
        page=api.list(**args).execute()
        items.extend(page.get('items', []))
        if not page.get('nextPageToken'): return items
        args['pageToken']=page['nextPageToken']

@tool
def today_schedule() -> str:
    """Read today's schedule in Asia/Colombo from the primary Google Calendar."""
    start = datetime.combine(datetime.now(TZ).date(), time.min, tzinfo=TZ)
    items = get_events(start,start+timedelta(days=1))
    return '\n'.join(f"{e['start'].get('dateTime',e['start'].get('date'))} — {e.get('summary','Untitled')}" for e in items) or 'No events today.'

@tool
def create_calendar_event(title: str, start: str, end: str) -> str:
    """Create a Google Calendar event after explicit confirmation. Use ISO 8601 timestamps with offsets."""
    a,b=datetime.fromisoformat(start),datetime.fromisoformat(end)
    if a.tzinfo is None or b.tzinfo is None or b<=a:
        return 'Provide valid start and end with UTC offsets; end must be later.'
    conflicts = get_events(a,b)
    if conflicts:
        return 'Time overlaps existing calendar events. Choose another time.'
    if input(f'Create {title!r} from {a.isoformat()} to {b.isoformat()}? [y/N]: ').strip().lower()!='y':
        return 'Cancelled by user.'
    event=service().events().insert(calendarId='primary', body={'summary':title,'start':{'dateTime':a.isoformat(),'timeZone':'Asia/Colombo'},'end':{'dateTime':b.isoformat(),'timeZone':'Asia/Colombo'}}).execute()
    return 'Created event: '+event.get('htmlLink', event['id'])
