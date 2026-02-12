import os

import requests
from dotenv import load_dotenv

load_dotenv()

BASE_URL = "https://graph.facebook.com/v21.0"


class MetaAdsClient:
    """Client for interacting with the Meta Ads API."""

    def __init__(self, access_token: str | None = None):
        self.access_token = access_token or os.environ["META_ADS_ACCESS_TOKEN"]

    def _get(self, endpoint: str, params: dict | None = None) -> dict:
        """Make an authenticated GET request to the Graph API."""
        params = params or {}
        params["access_token"] = self.access_token
        response = requests.get(f"{BASE_URL}/{endpoint}", params=params)
        try:
            data = response.json()
        except requests.exceptions.JSONDecodeError:
            raise Exception(
                f"Meta API returned non-JSON response (HTTP {response.status_code}): "
                f"{response.text[:200]}"
            )
        if "error" in data:
            raise Exception(f"Meta API error: {data['error'].get('message', data['error'])}")
        response.raise_for_status()
        return data

    def debug_token(self) -> dict:
        """Check token validity and permissions."""
        data = self._get("debug_token", params={
            "input_token": self.access_token,
        })
        return data.get("data", data)

    def get_ad_accounts(self) -> list[dict]:
        """Fetch all ad accounts accessible with the current token."""
        data = self._get("me/adaccounts", params={
            "fields": "id,name,account_status,currency,balance",
        })
        return data.get("data", [])

    def get_campaigns(self, account_id: str) -> list[dict]:
        """Fetch campaigns for a given ad account.

        Args:
            account_id: The ad account ID (e.g., 'act_123456789').
        """
        data = self._get(f"{account_id}/campaigns", params={
            "fields": "id,name,status,objective,daily_budget,lifetime_budget",
        })
        return data.get("data", [])

    def get_account_insights(self, account_id: str, date_preset: str = "last_7d") -> list[dict]:
        """Fetch performance insights for an ad account.

        Args:
            account_id: The ad account ID (e.g., 'act_123456789').
            date_preset: Date range preset (e.g., 'today', 'last_7d', 'last_30d').
        """
        data = self._get(f"{account_id}/insights", params={
            "fields": "impressions,clicks,spend,cpc,cpm,ctr,reach,actions",
            "date_preset": date_preset,
        })
        return data.get("data", [])
