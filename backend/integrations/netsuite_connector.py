import httpx
from config import config
from typing import Dict, Any, Optional

class NetSuiteConnector:
    """
    Connector for NetSuite ERP API
    Fetches financial data, orders, customers, and revenue metrics
    """

    def __init__(self):
        self.account_id = config.NETSUITE_ACCOUNT_ID
        self.base_url = config.NETSUITE_API_URL
        self.client = httpx.AsyncClient()

    async def get_erp_data(self, query: str) -> Optional[Dict[str, Any]]:
        """
        Fetch relevant ERP data based on the query

        Args:
            query: User's natural language query

        Returns:
            Dictionary with ERP data or None if API call fails
        """

        if not self.account_id:
            return None

        try:
            # Fetch revenue data
            revenue_data = await self._get_revenue_data()

            # Fetch customer data
            customers = await self._get_customers()

            # Fetch orders
            orders = await self._get_orders()

            return {
                "revenue_data": revenue_data,
                "customers": customers,
                "orders": orders,
                "revenue_current_month": revenue_data.get("current_month", 0) if revenue_data else 0,
                "revenue_last_month": revenue_data.get("last_month", 0) if revenue_data else 0,
                "revenue_ytd": revenue_data.get("ytd", 0) if revenue_data else 0,
                "top_customers": [c.get("name") for c in customers[:5]] if customers else [],
                "regional_breakdown": revenue_data.get("by_region", {}) if revenue_data else {}
            }

        except Exception as e:
            print(f"NetSuite API error: {e}")
            return None

    async def _get_revenue_data(self) -> Optional[Dict[str, Any]]:
        """Fetch revenue data from NetSuite"""
        try:
            # In production, use OAuth2 authentication
            headers = {
                "Content-Type": "application/json",
                "Accept": "application/json"
            }
            # This would be a real NetSuite REST API call
            # For now, return None to indicate not configured
            return None
        except Exception as e:
            print(f"Error fetching revenue data: {e}")
        return None

    async def _get_customers(self) -> Optional[list]:
        """Fetch customers from NetSuite"""
        try:
            headers = {
                "Content-Type": "application/json",
                "Accept": "application/json"
            }
            # This would be a real NetSuite REST API call
            return []
        except Exception as e:
            print(f"Error fetching customers: {e}")
        return []

    async def _get_orders(self) -> Optional[list]:
        """Fetch orders from NetSuite"""
        try:
            headers = {
                "Content-Type": "application/json",
                "Accept": "application/json"
            }
            # This would be a real NetSuite REST API call
            return []
        except Exception as e:
            print(f"Error fetching orders: {e}")
        return []

    async def close(self):
        """Close the HTTP client"""
        await self.client.aclose()
