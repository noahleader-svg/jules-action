import google.generativeai as genai
import os

def clean_transcript(transcript_text, user_context, api_key=None):
    """
    Clean the transcript using Gemini.
    """
    if not api_key:
        api_key = os.environ.get("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("Gemini API Key not found. Please set GEMINI_API_KEY environment variable.")

    genai.configure(api_key=api_key)

    # Model configuration
    generation_config = {
        "temperature": 0.2,
        "top_p": 0.95,
        "top_k": 64,
        "max_output_tokens": 8192,
    }

    # Use gemini-1.5-pro as a proxy for "Gemini pro 3" (assuming it meant latest high tier)
    model = genai.GenerativeModel(
        model_name="gemini-1.5-pro",
        generation_config=generation_config,
    )

    # Construct prompt
    prompt = f"""
    You are an expert meeting secretary. Your task is to clean up a raw meeting transcript.

    CONTEXT:
    - Meeting Title: {user_context.get('meeting_title', 'Unknown')}
    - User's Working Location: {user_context.get('working_location', 'Unknown')}
    - Potential Meeting Rooms: {', '.join(user_context.get('room_resources', []))}
    - The user attended from the location specified above.

    INSTRUCTIONS:
    1. Identify the user in the transcript.
       - If the transcript attributes speech to a Room Name (e.g., "Conference Room A"), and that room matches the user's location or the meeting room, assume that speaker IS the user.
       - Rename that speaker to "Me" or "The User".
    2. Fix grammar, remove filler words (um, ah), and clarify sentences without changing the meaning.
    3. Format the output as a clean, readable script.
    4. Summarize action items at the end.

    RAW TRANSCRIPT:
    {transcript_text}
    """

    response = model.generate_content(prompt)

    return response.text
