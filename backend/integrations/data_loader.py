import json
from typing import Dict, Any
from .hubspot_connector import HubSpotConnector
from .netsuite_connector import NetSuiteConnector
from .mock_data import get_mock_data

class DataLoader:
    """
    Orchestrates data loading from multiple sources
    Combines HubSpot (CRM), NetSuite (ERP), and other integrations
    """

    def __init__(self):
        self.hubspot = HubSpotConnector()
        self.netsuite = NetSuiteConnector()
        self.use_mock_data = True  # For demo purposes

    async def initialize(self):
        """Initialize connections to data sources"""
        print("Initializing data connectors...")
        # In production, establish real connections
        # For now, we'll use mock data for the demo

    async def fetch_context_data(self, query: str) -> Dict[str, Any]:
        """
        Fetch relevant context data based on the query

        Args:
            query: User's natural language query

        Returns:
            Dictionary with data from various sources
        """

        if self.use_mock_data:
            # Use mock data for MVP demo
            return get_mock_data(query)

        # In production, fetch real data:
        context_data = {}

        try:
            # Fetch HubSpot data
            hubspot_data = await self.hubspot.get_crm_data(query)
            if hubspot_data:
                context_data["hubspot"] = hubspot_data
        except Exception as e:
            print(f"Error fetching HubSpot data: {e}")

        try:
            # Fetch NetSuite data
            netsuite_data = await self.netsuite.get_erp_data(query)
            if netsuite_data:
                context_data["netsuite"] = netsuite_data
        except Exception as e:
            print(f"Error fetching NetSuite data: {e}")

        # Combine and correlate data across sources
        enriched_data = self._correlate_data(context_data)

        return enriched_data

    def _correlate_data(self, context_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Correlate data across sources
        Create relationships between entities (customers, regions, revenue)
        """

        correlations = {
            "customer_revenue_map": {},
            "region_analysis": {},
            "pipeline_to_revenue": {}
        }

        if "hubspot" in context_data and "netsuite" in context_data:
            # Match customers across systems
            hubspot_contacts = set(context_data.get("hubspot", {}).get("customer_names", []))
            netsuite_customers = set(context_data.get("netsuite", {}).get("top_customers", []))

            matched = hubspot_contacts & netsuite_customers
            correlations["matched_customers"] = list(matched)

        context_data["correlations"] = correlations
        return context_data
