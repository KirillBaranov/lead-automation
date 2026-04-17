"""
Poller — periodically fetches leads from external APIs (CRM, ad platforms, etc.).
Swap fetch_from_external_api() for the real integration: AmoCRM, Bitrix, VK Leads, etc.
"""
import httpx

from python.database import Lead


async def fetch_from_external_api() -> list[Lead]:
    """
    Stub: replace URL and auth with real integration.
    Example targets: AmoCRM /leads, Bitrix24 crm.lead.list, VK Ads leads export.
    """
    # Example: AmoCRM
    # async with httpx.AsyncClient() as client:
    #     resp = await client.get(
    #         "https://your-domain.amocrm.ru/api/v4/leads",
    #         headers={"Authorization": f"Bearer {settings.AMOCRM_TOKEN}"},
    #     )
    #     items = resp.json().get("_embedded", {}).get("leads", [])
    #     return [Lead(name=i["name"], phone=..., source="amocrm") for i in items]

    return []  # replace with real implementation


async def poll_leads() -> list[Lead]:
    leads = []
    leads.extend(await fetch_from_external_api())
    return leads
