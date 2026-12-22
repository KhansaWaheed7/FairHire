import base64
from email.mime.text import MIMEText
from pathlib import Path
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

SCOPES = ["https://www.googleapis.com/auth/gmail.send"]
BASE_DIR = Path(__file__).resolve().parent.parent
CREDENTIALS_FILE = BASE_DIR / "credentials.json"
TOKEN_FILE = BASE_DIR / "token.json"

def get_gmail_service():
    if not CREDENTIALS_FILE.exists():
        raise FileNotFoundError(
            "credentials.json is missing. Download an OAuth Desktop App client JSON "
            "from Google Cloud and place it in the FairHire project root."
        )
    creds = None
    if TOKEN_FILE.exists():
        creds = Credentials.from_authorized_user_file(str(TOKEN_FILE), SCOPES)
    if creds and creds.expired and creds.refresh_token:
        creds.refresh(Request())
    if not creds or not creds.valid:
        flow = InstalledAppFlow.from_client_secrets_file(str(CREDENTIALS_FILE), SCOPES)
        creds = flow.run_local_server(port=0)
        TOKEN_FILE.write_text(creds.to_json(), encoding="utf-8")
    return build("gmail", "v1", credentials=creds)

def send_interview_email(to_email, candidate_name, job_title, interview_slot):
    if not to_email:
        raise ValueError("Candidate email is missing. Add a valid email before sending.")
    service = get_gmail_service()
    body = (
        f"Hello {candidate_name or 'Candidate'},\n\n"
        f"We would like to invite you to an interview for the {job_title} position.\n"
        f"Proposed interview slot: {interview_slot}\n\n"
        "Please reply to confirm your availability.\n\n"
        "Regards,\nRecruitment Team"
    )
    message = MIMEText(body)
    message["to"] = to_email
    message["subject"] = f"Interview Invitation – {job_title}"
    raw = base64.urlsafe_b64encode(message.as_bytes()).decode()
    return service.users().messages().send(userId="me", body={"raw": raw}).execute()
