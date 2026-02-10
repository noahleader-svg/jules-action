# Meeting Transcript Cleaner Tool

This tool automates the process of cleaning up meeting transcripts stored in Google Drive. It uses:
1.  **Google Calendar API**: To identify the meeting, your working location, and potential room resources to correctly attribute speakers.
2.  **Google Drive & Docs API**: To find the transcript file and save the cleaned output as a new Google Doc.
3.  **Gemini API**: To intelligently clean the transcript, fix grammar, and summarize action items.

## Prerequisites

### 1. Google Cloud Project Setup
1.  Go to the [Google Cloud Console](https://console.cloud.google.com/).
2.  Create a new project.
3.  Enable the following APIs:
    *   Google Drive API
    *   Google Calendar API
    *   Google Docs API
4.  Configure the OAuth Consent Screen (External or Internal).
5.  Create **OAuth 2.0 Client ID** credentials (Application type: Desktop App).
6.  Download the JSON file and rename it to `credentials.json`.
7.  Place `credentials.json` in this directory (`transcript_cleaner/`).

### 2. Gemini API Key
1.  Get an API key from [Google AI Studio](https://aistudio.google.com/).
2.  Set it as an environment variable:
    ```bash
    export GEMINI_API_KEY="your_api_key_here"
    ```
    Or you will be prompted to enter it when running the script.

## Installation

1.  Install Python dependencies:
    ```bash
    pip install -r requirements.txt
    ```

## Usage

Run the script:

```bash
python main.py
```

1.  The script will open a browser window to authenticate with your Google account.
2.  Grant the requested permissions (Calendar Read, Drive Read/Write, Docs Create).
3.  Select the meeting from the list of recent meetings.
4.  Select the corresponding transcript file found in your Drive.
5.  Wait for Gemini to process the text.
6.  The cleaned transcript will be saved as a new Google Doc, and the link will be printed.

## Notes
-   The tool attempts to identify which room you were in based on your Calendar "Working Location" and the meeting's attendees (looking for room resources).
-   If the transcript attributes speech to that room, the tool will rename the speaker to "Me" or "The User".
