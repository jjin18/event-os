"""Integration clients — implement with real APIs (Luma, Clay, HubSpot, Airtable, Gmail)."""

import httpx


async def proxycurl_profile(linkedin_url: str, api_key: str) -> dict:
    """Proxycurl LinkedIn person profile — see Nubela API docs."""
    async with httpx.AsyncClient(timeout=60.0) as client:
        r = await client.get(
            "https://nubela.co/proxycurl/api/v2/linkedin",
            params={"url": linkedin_url},
            headers={"Authorization": f"Bearer {api_key}"},
        )
        r.raise_for_status()
        return r.json()


async def github_user_events(login: str, token: str) -> list[dict]:
    """Recent public events for activity signal."""
    async with httpx.AsyncClient(timeout=30.0) as client:
        r = await client.get(
            f"https://api.github.com/users/{login}/events/public",
            headers={
                "Authorization": f"Bearer {token}",
                "Accept": "application/vnd.github+json",
            },
        )
        r.raise_for_status()
        return r.json()[:20]
