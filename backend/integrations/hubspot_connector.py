import httpx
from config import config
from typing import Dict, Any, Optional

class HubSpotConnector:
    """
    Connector for HubSpot CRM API
    Fetches contacts, deals, and pipeline data
    """

    def __init__(self):
        self.api_key = config.HUBSPOT_API_KEY
        self.base_url = config.HUBSPOT_API_URL
        self.client = httpx.AsyncClient()

    async def get_crm_data(self, query: str) -> Optional[Dict[str, Any]]:
        """
        Fetch relevant CRM data based on the query

        Args:
            query: User's natural language query

        Returns:
            Dictionary with CRM data or None if API call fails
        """

        if not self.api_key:
            return None

        try:
            # Fetch contacts
            contacts = await self._get_contacts()

            # Fetch deals/pipeline
            deals = await self._get_deals()

            # Fetch companies
            companies = await self._get_companies()

            return {
                "contacts": contacts,
                "deals": deals,
                "companies": companies,
                "contacts_count": len(contacts) if contacts else 0,
                "pipeline_value": sum([d.get("amount", 0) for d in deals]) if deals else 0,
                "deals_by_stage": self._group_deals_by_stage(deals) if deals else {}
            }

        except Exception as e:
            print(f"HubSpot API error: {e}")
            return None

    async def _get_contacts(self) -> Optional[list]:
        """Fetch contacts from HubSpot"""
        try:
            headers = {"Authorization": f"Bearer {self.api_key}"}
            response = await self.client.get(
                f"{self.base_url}/crm/v3/objects/contacts",
                headers=headers,
                timeout=10.0
            )
            if response.status_code == 200:
                data = response.json()
                return data.get("results", [])
        except Exception as e:
            print(f"Error fetching contacts: {e}")
        return []

    async def _get_deals(self) -> Optional[list]:
        """Fetch deals from HubSpot"""
        try:
            headers = {"Authorization": f"Bearer {self.api_key}"}
            response = await self.client.get(
                f"{self.base_url}/crm/v3/objects/deals",
                headers=headers,
                timeout=10.0
            )
            if response.status_code == 200:
                data = response.json()
                return data.get("results", [])
        except Exception as e:
            print(f"Error fetching deals: {e}")
        return []

    async def _get_companies(self) -> Optional[list]:
        """Fetch companies from HubSpot"""
        try:
            headers = {"Authorization": f"Bearer {self.api_key}"}
            response = await self.client.get(
                f"{self.base_url}/crm/v3/objects/companies",
                headers=headers,
                timeout=10.0
            )
            if response.status_code == 200:
                data = response.json()
                return data.get("results", [])
        except Exception as e:
            print(f"Error fetching companies: {e}")
        return []

    def _group_deals_by_stage(self, deals: list) -> Dict[str, int]:
        """Group deals by their stage"""
        stages = {}
        for deal in deals:
            stage = deal.get("properties", {}).get("dealstage", "Unknown")
            stages[stage] = stages.get(stage, 0) + 1
        return stages

    async def close(self):
        """Close the HTTP client"""
        await self.client.aclose()
