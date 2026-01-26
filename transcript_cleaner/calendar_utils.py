from googleapiclient.discovery import build
import datetime
from dateutil import parser
import pytz

def get_calendar_service(creds):
    return build('calendar', 'v3', credentials=creds)

def get_recent_meetings(service, days=1):
    """
    Get meetings from the last `days` days up to now.
    """
    now = datetime.datetime.now(datetime.timezone.utc)
    start_time = (now - datetime.timedelta(days=days)).isoformat()
    end_time = now.isoformat()

    print(f"Fetching meetings from {start_time} to {end_time}...")
    events_result = service.events().list(
        calendarId='primary',
        timeMin=start_time,
        timeMax=end_time,
        maxResults=20,
        singleEvents=True,
        orderBy='startTime'
    ).execute()
    events = events_result.get('items', [])

    # Filter out working location events or pure out-of-office from this list if possible,
    # though usually we want actual meetings.
    meetings = [e for e in events if e.get('eventType', 'default') == 'default']
    return meetings

def get_working_location(service, check_date):
    """
    Check the calendar for working location on a specific date.
    check_date: datetime object (aware or naive)
    """
    # Start of day in UTC (approximation, ideally should respect user timezone but we'll scan the whole day)
    # Actually, working locations are often all-day events.

    # Let's define the window as the full day of the check_date
    start_of_day = check_date.replace(hour=0, minute=0, second=0, microsecond=0)
    end_of_day = check_date.replace(hour=23, minute=59, second=59, microsecond=0)

    # Ensure they are ISO formatted strings
    if start_of_day.tzinfo is None:
         start_of_day = start_of_day.replace(tzinfo=datetime.timezone.utc) # Fallback
         end_of_day = end_of_day.replace(tzinfo=datetime.timezone.utc)

    timeMin = start_of_day.isoformat()
    timeMax = end_of_day.isoformat()

    events_result = service.events().list(
        calendarId='primary',
        timeMin=timeMin,
        timeMax=timeMax,
        eventTypes=['workingLocation'], # This is a specific filter for working locations
        singleEvents=True
    ).execute()

    items = events_result.get('items', [])
    if not items:
        return "Unknown Location"

    # There might be multiple? Return the first one.
    location_event = items[0]

    # The structure of working location event:
    # It might have 'workingLocationProperties'
    props = location_event.get('workingLocationProperties', {})
    if props:
        type_ = props.get('type')
        if type_ == 'homeOffice':
            return "Home"
        elif type_ == 'officeLocation':
            # Try to get desk or building info?
            # usually label is in location field or summary
            return location_event.get('workingLocationProperties', {}).get('officeLocation', {}).get('label', 'Office')
        elif type_ == 'customLocation':
             return props.get('customLocation', {}).get('label', 'Custom Location')

    # Fallback
    return location_event.get('summary', 'Unknown Location')

def extract_room_info(event):
    """
    Extract potential room names from event location and attendees.
    """
    location = event.get('location', '')

    rooms = []

    # Check attendees for resources
    if 'attendees' in event:
        for attendee in event['attendees']:
            # resource: boolean - Whether this is a resource.
            if attendee.get('resource', False):
                rooms.append(attendee.get('displayName', attendee.get('email')))

    return {
        "location_field": location,
        "resource_rooms": rooms
    }
