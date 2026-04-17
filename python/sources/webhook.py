"""
Webhook receiver — accepts leads from web forms (Tilda, Bitrix, custom sites).
Validates secret header, normalises payload into Lead.
"""
from fastapi import APIRouter, Header, HTTPException
from pydantic import BaseModel

from python.config import settings
from python.database import Lead

router = APIRouter()


class WebhookPayload(BaseModel):
    name: str = ""
    phone: str = ""
    email: str = ""
    comment: str = ""
    # Tilda sends these field names
    Name: str = ""
    Phone: str = ""
    Email: str = ""
    Comment: str = ""


@router.post("/webhook/lead")
async def receive_lead(payload: WebhookPayload, x_secret: str = Header(default="")):
    if x_secret != settings.WEBHOOK_SECRET:
        raise HTTPException(status_code=403, detail="Invalid secret")

    return Lead(
        name=payload.name or payload.Name,
        phone=payload.phone or payload.Phone,
        email=payload.email or payload.Email,
        comment=payload.comment or payload.Comment,
        source="webhook",
    )
