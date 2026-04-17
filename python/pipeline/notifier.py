import httpx

from python.config import settings
from python.database import Lead

SOURCE_LABELS = {
    "webhook": "Сайт / форма",
    "amocrm": "AmoCRM",
    "vk": "VK Leads",
    "telegram": "Telegram",
}


def _format(lead: Lead) -> str:
    source = SOURCE_LABELS.get(lead.source, lead.source)
    lines = [
        f"Новый лид · {source}",
        "",
        f"Имя: {lead.name or '—'}",
        f"Телефон: {lead.phone or '—'}",
        f"Email: {lead.email or '—'}",
    ]
    if lead.comment:
        lines.append(f"Комментарий: {lead.comment}")
    return "\n".join(lines)


async def notify_telegram(lead: Lead):
    url = f"https://api.telegram.org/bot{settings.TELEGRAM_BOT_TOKEN}/sendMessage"
    async with httpx.AsyncClient() as client:
        await client.post(url, json={
            "chat_id": settings.TELEGRAM_CHAT_ID,
            "text": _format(lead),
            "parse_mode": "HTML",
        })
