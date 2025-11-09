"""
Mock data for Orion MVP demonstration
Simulates real HubSpot and NetSuite data for demo purposes
"""

def get_mock_data(query: str) -> dict:
    """
    Return mock data based on the query
    This simulates pulling data from HubSpot and NetSuite
    """

    # Check query type to return relevant data
    query_lower = query.lower()

    # Base mock data structure
    mock_data = {
        "hubspot": {
            "contacts_count": 1250,
            "customer_names": ["Acme Corp", "TechVision Inc", "Global Solutions", "Innovation Labs"],
            "pipeline_value": 2500000,
            "deals_by_stage": {
                "Qualified Lead": 45,
                "Negotiation": 18,
                "Proposal": 32,
                "Closed Won": 89,
                "Closed Lost": 12
            },
            "recent_changes": "5 new deals in EMEA region this week"
        },
        "netsuite": {
            "revenue_current_month": 450000,
            "revenue_last_month": 520000,
            "revenue_ytd": 5200000,
            "top_customers": ["Acme Corp", "TechVision Inc", "Global Solutions"],
            "regional_breakdown": {
                "North America": 200000,
                "Europe": 150000,
                "APAC": 100000
            },
            "monthly_trend": {
                "January": 480000,
                "February": 510000,
                "March": 520000,
                "April": 485000,
                "May": 450000
            }
        },
        "analytics": {
            "trend": "Declining",
            "yoy_change": "-15%",
            "mom_change": "-13.5%"
        }
    }

    # Customize response based on query
    if "revenue" in query_lower or "down" in query_lower:
        # Add more detailed revenue analysis
        mock_data["analysis"] = {
            "primary_factors": [
                "Seasonal slowdown (May typically slower than April)",
                "EMEA region showing weakness (-22% MoM)",
                "Enterprise segment declining (-18% MoM)",
                "3 major deals pushed to June"
            ],
            "customer_impact": {
                "Acme Corp": {"status": "payment delayed", "impact": -80000},
                "TechVision Inc": {"status": "active", "impact": 120000},
                "Global Solutions": {"status": "renewal pending", "impact": -60000}
            }
        }

    if "emea" in query_lower or "region" in query_lower:
        mock_data["regional_detail"] = {
            "EMEA": {
                "revenue": 150000,
                "previous_month": 192000,
                "change_percent": -21.9,
                "key_accounts": ["TechVision Inc", "Innovation Labs"],
                "issues": [
                    "Brexit-related logistics delays",
                    "Key account (Acme) in procurement freeze"
                ]
            }
        }

    if "pipeline" in query_lower:
        mock_data["pipeline_analysis"] = {
            "total_pipeline": 2500000,
            "weighted_forecast": 1250000,
            "conversion_rate": 0.35,
            "average_deal_size": 45000,
            "sales_cycle_days": 45
        }

    return mock_data
