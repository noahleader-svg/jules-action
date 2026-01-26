import os
import sys
from dateutil import parser
import datetime
from dotenv import load_dotenv

# Add current directory to path so we can import modules
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from auth import get_credentials
from calendar_utils import get_calendar_service, get_recent_meetings, get_working_location, extract_room_info
from drive_utils import get_drive_service, get_docs_service, find_transcript_candidate, read_file_content, save_to_doc
from gemini_utils import clean_transcript

def check_setup():
    """Checks for necessary credentials and configuration."""
    print("Checking environment setup...")

    # Check for credentials.json
    creds_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'credentials.json')
    if not os.path.exists(creds_path):
        print("\n[MISSING] Google Cloud Credentials")
        print("1. Go to https://console.cloud.google.com/apis/credentials")
        print("2. Create OAuth 2.0 Client ID (Desktop App).")
        print("3. Download JSON and save as 'credentials.json' in this directory.")
        print(f"   Expected path: {creds_path}")
        return False

    # Check for Gemini API Key
    load_dotenv() # Load from .env if it exists
    if not os.environ.get("GEMINI_API_KEY"):
        print("\n[MISSING] Gemini API Key")
        print("1. Go to https://aistudio.google.com/app/apikey")
        print("2. Create a new API key.")

        key = input("\nEnter your Gemini API Key to continue (or press Enter to exit): ").strip()
        if key:
            # Offer to save to .env
            save = input("Save this key to .env file for future use? (y/n): ").lower()
            if save == 'y':
                with open(".env", "a") as f:
                    f.write(f"\nGEMINI_API_KEY={key}\n")
                print("Key saved to .env")

            os.environ["GEMINI_API_KEY"] = key
        else:
            return False

    print("Setup complete.\n")
    return True

def main():
    print("Welcome to the Meeting Transcript Cleaner Tool")
    print("--------------------------------------------")

    if not check_setup():
        print("Exiting due to missing configuration.")
        return

    # 1. Authenticate
    print("Authenticating with Google...")
    try:
        creds = get_credentials()
    except Exception as e:
        print(f"Error authenticating: {e}")
        return

    calendar_service = get_calendar_service(creds)
    drive_service = get_drive_service(creds)
    docs_service = get_docs_service(creds)

    # 2. Get recent meetings
    meetings = get_recent_meetings(calendar_service, days=3) # Look back 3 days

    if not meetings:
        print("No recent meetings found.")
        return

    print("\nRecent Meetings:")
    for idx, event in enumerate(meetings):
        start = event['start'].get('dateTime', event['start'].get('date'))
        try:
             dt = parser.parse(start).strftime("%Y-%m-%d %H:%M")
        except:
             dt = start
        print(f"{idx + 1}. {event.get('summary', 'No Title')} ({dt})")

    choice = input("\nSelect a meeting (number): ")
    try:
        selected_index = int(choice) - 1
        if selected_index < 0 or selected_index >= len(meetings):
            print("Invalid selection.")
            return
        selected_meeting = meetings[selected_index]
    except ValueError:
        print("Invalid input.")
        return

    print(f"\nSelected: {selected_meeting.get('summary')}")

    # 3. Context Extraction
    print("Extracting context...")

    # Start time parsing
    start_str = selected_meeting['start'].get('dateTime', selected_meeting['start'].get('date'))
    start_dt = parser.parse(start_str)

    # Working Location
    working_location = get_working_location(calendar_service, start_dt)
    print(f"Detected Working Location: {working_location}")

    # Room Info
    room_info = extract_room_info(selected_meeting)
    print(f"Detected Room Resources: {room_info['resource_rooms']}")

    # 4. Find Transcript
    print("Searching for transcript files...")
    candidates = find_transcript_candidate(drive_service, selected_meeting.get('summary', ''), start_str)

    if not candidates:
        print("No transcript files found automatically.")
        # Optional: Allow manual input of file ID?
        # For now, just exit
        print("Please ensure the transcript is in Drive and shares the meeting title or was created recently.")
        return

    print("\nPotential Transcripts:")
    for idx, f in enumerate(candidates):
        print(f"{idx + 1}. {f['name']} (Created: {f['createdTime']})")

    t_choice = input("\nSelect transcript file (number): ")
    try:
        t_index = int(t_choice) - 1
        if t_index < 0 or t_index >= len(candidates):
            print("Invalid selection.")
            return
        selected_file = candidates[t_index]
    except ValueError:
        print("Invalid input.")
        return

    # 5. Read Content
    print(f"Reading {selected_file['name']}...")
    content = read_file_content(drive_service, selected_file['id'], selected_file['mimeType'])

    # 6. Process with Gemini
    print("Processing with Gemini (this may take a minute)...")

    user_context = {
        "meeting_title": selected_meeting.get('summary'),
        "working_location": working_location,
        "room_resources": room_info['resource_rooms']
    }

    # Get API Key
    # already checked in check_setup but good to be safe or just use env
    api_key = os.environ.get("GEMINI_API_KEY")

    try:
        cleaned_text = clean_transcript(content, user_context, api_key)
    except Exception as e:
        print(f"Error processing with Gemini: {e}")
        return

    # 7. Save
    print("Saving result...")
    new_title = f"Cleaned Transcript: {selected_meeting.get('summary')}"

    try:
        doc_id = save_to_doc(docs_service, drive_service, new_title, cleaned_text)
        print(f"Success! Document created with ID: {doc_id}")
    except Exception as e:
        print(f"Failed to save to Google Doc: {e}")
        print("Saving to local Markdown file instead...")
        filename = f"cleaned_transcript_{selected_meeting.get('summary').replace(' ', '_')}.md"
        with open(filename, 'w') as f:
            f.write(cleaned_text)
        print(f"Saved to {filename}")

if __name__ == '__main__':
    main()
