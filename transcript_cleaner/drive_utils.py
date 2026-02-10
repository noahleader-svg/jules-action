from googleapiclient.discovery import build
from googleapiclient.http import MediaIoBaseDownload
import io
import datetime
from dateutil import parser

def get_drive_service(creds):
    return build('drive', 'v3', credentials=creds)

def get_docs_service(creds):
    return build('docs', 'v1', credentials=creds)

def find_transcript_candidate(service, meeting_title, meeting_start_time):
    """
    Search for a transcript file that matches the meeting.
    Strategies:
    1. Search for files with meeting title in name.
    2. Search for files created shortly after meeting start time.
    """

    # Clean meeting title for search (remove special chars if needed)
    # For now, just try exact substring match
    # Escape single quotes in title for Drive API query
    safe_title = meeting_title.replace("'", "\\'")
    query = f"name contains '{safe_title}' and mimeType != 'application/vnd.google-apps.folder' and trashed = false"

    print(f"Searching Drive with query: {query}")
    results = service.files().list(
        q=query,
        pageSize=10,
        fields="nextPageToken, files(id, name, createdTime, mimeType)"
    ).execute()
    items = results.get('files', [])

    # Filter by time if possible?
    # Meet transcripts are usually created *during* or *after* the meeting.
    # Let's filter candidates that are created within, say, 24 hours of the meeting.

    candidates = []

    try:
        meeting_dt = parser.parse(meeting_start_time)

        for item in items:
            created_dt = parser.parse(item['createdTime'])
            # Check if created within -1 hour to +24 hours of meeting start (generous window)
            diff = (created_dt - meeting_dt).total_seconds()
            if -3600 < diff < 86400: # 24 hours
                candidates.append(item)
    except Exception as e:
        print(f"Error parsing dates: {e}")
        candidates = items # Fallback to name match only

    return candidates

def read_file_content(drive_service, file_id, mime_type):
    """
    Read content of a file from Drive.
    """
    if mime_type == 'application/vnd.google-apps.document':
        # Export Google Doc as plain text
        request = drive_service.files().export_media(fileId=file_id, mimeType='text/plain')
    else:
        # Download binary (text files, etc)
        request = drive_service.files().get_media(fileId=file_id)

    fh = io.BytesIO()
    downloader = MediaIoBaseDownload(fh, request)
    done = False
    while done is False:
        status, done = downloader.next_chunk()

    return fh.getvalue().decode('utf-8')

def save_to_doc(docs_service, drive_service, title, content):
    """
    Create a new Google Doc and insert content.
    """
    # 1. Create file in Drive
    # Ideally we use Docs API to create, or Drive API.
    # Drive API create allows setting title immediately.
    # Docs API 'create' method also exists.

    doc = docs_service.documents().create(body={'title': title}).execute()
    doc_id = doc.get('documentId')

    # 2. Insert text
    # We need to batch update
    # Note: Text insertion index 1 is usually the start.

    requests = [
        {
            'insertText': {
                'location': {
                    'index': 1,
                },
                'text': content
            }
        }
    ]

    docs_service.documents().batchUpdate(
        documentId=doc_id, body={'requests': requests}).execute()

    print(f"Created new document: https://docs.google.com/document/d/{doc_id}")
    return doc_id
