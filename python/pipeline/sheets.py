"""
Appends a lead row to Google Sheets.
Requires a service account credentials.json with editor access to the spreadsheet.
"""
import gspread
from google.oauth2.service_account import Credentials

from python.config import settings
from python.database import Lead

SCOPES = ["https://www.googleapis.com/auth/spreadsheets"]
HEADERS = ["Дата", "Имя", "Телефон", "Email", "Источник", "Комментарий"]


def _get_sheet():
    creds = Credentials.from_service_account_file(settings.GOOGLE_CREDENTIALS_JSON, scopes=SCOPES)
    gc = gspread.authorize(creds)
    return gc.open_by_key(settings.GOOGLE_SPREADSHEET_ID).sheet1


def ensure_headers(sheet):
    if not sheet.row_values(1):
        sheet.append_row(HEADERS)


def append_lead(lead: Lead):
    if not settings.GOOGLE_SPREADSHEET_ID:
        return
    sheet = _get_sheet()
    ensure_headers(sheet)
    sheet.append_row([
        lead.created_at[:16].replace("T", " "),
        lead.name,
        lead.phone,
        lead.email,
        lead.source,
        lead.comment,
    ])
