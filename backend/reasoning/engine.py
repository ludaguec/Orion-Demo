from langchain.chat_models import ChatOpenAI
from langchain.prompts import ChatPromptTemplate, PromptTemplate
from langchain.chains import LLMChain
from langchain.schema import HumanMessage, SystemMessage
from config import config
import json
from typing import Dict, Any

class ReasoningEngine:
    """
    Core reasoning engine powered by LangChain + GPT-4
    Interprets relationships between data, context, and intent
    """

    def __init__(self):
        self.llm = ChatOpenAI(
            model_name=config.OPENAI_MODEL,
            temperature=0.2,
            openai_api_key=config.OPENAI_API_KEY,
            max_tokens=2000
        )

    async def reason(self, query: str, context_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Process a natural language query and reason across context data

        Args:
            query: Natural language question (e.g., "Why is revenue down?")
            context_data: Dictionary of data from integrations

        Returns:
            Dictionary with answer, reasoning, and sources
        """

        # System prompt for Orion
        system_prompt = """You are Orion, an enterprise reasoning AI that interprets business data.
Your role is to:
1. Understand the user's question about their business metrics
2. Analyze the provided context data from HubSpot (CRM), NetSuite (ERP), and other sources
3. Identify relationships and patterns in the data
4. Provide clear, actionable insights with transparent reasoning
5. Cite data sources

Always structure your response with:
- A clear, concise answer to the question
- The reasoning behind your answer (what data did you look at)
- Specific metrics and changes
- Actionable recommendations if appropriate"""

        # Format context data
        context_str = self._format_context(context_data)

        # Build the prompt
        user_message = f"""Based on the following enterprise data, answer this question: "{query}"

Context Data:
{context_str}

Please provide:
1. Direct answer to the question
2. Key metrics that support your answer
3. Recommendations for action (if applicable)"""

        try:
            # Call the LLM
            messages = [
                SystemMessage(content=system_prompt),
                HumanMessage(content=user_message)
            ]

            response = self.llm(messages)
            answer_text = response.content

            # Parse the response
            reasoning = self._extract_reasoning(answer_text)

            return {
                "answer": answer_text,
                "reasoning": reasoning,
                "sources": ["HubSpot", "NetSuite"],
                "confidence": 0.85  # Placeholder
            }

        except Exception as e:
            return {
                "answer": f"Error processing query: {str(e)}",
                "reasoning": "Failed to process",
                "sources": [],
                "confidence": 0.0
            }

    def _format_context(self, context_data: Dict[str, Any]) -> str:
        """Format context data for the prompt"""
        formatted = []

        if "hubspot" in context_data:
            hubspot_data = context_data["hubspot"]
            formatted.append("=== HubSpot CRM Data ===")
            formatted.append(f"Contacts: {hubspot_data.get('contacts_count', 'N/A')}")
            formatted.append(f"Pipeline Value: ${hubspot_data.get('pipeline_value', 0):,.0f}")
            formatted.append(f"Deals by Stage: {json.dumps(hubspot_data.get('deals_by_stage', {}))}")
            if hubspot_data.get("recent_changes"):
                formatted.append(f"Recent Changes: {hubspot_data['recent_changes']}")

        if "netsuite" in context_data:
            netsuite_data = context_data["netsuite"]
            formatted.append("\n=== NetSuite ERP Data ===")
            formatted.append(f"Revenue This Month: ${netsuite_data.get('revenue_current_month', 0):,.0f}")
            formatted.append(f"Revenue Last Month: ${netsuite_data.get('revenue_last_month', 0):,.0f}")
            formatted.append(f"Revenue YTD: ${netsuite_data.get('revenue_ytd', 0):,.0f}")
            formatted.append(f"Top Customers: {json.dumps(netsuite_data.get('top_customers', []))}")
            if netsuite_data.get("regional_breakdown"):
                formatted.append(f"Regional Revenue: {json.dumps(netsuite_data['regional_breakdown'])}")

        if "analytics" in context_data:
            analytics_data = context_data["analytics"]
            formatted.append("\n=== Analytics Data ===")
            formatted.append(f"Trend: {analytics_data.get('trend', 'N/A')}")
            formatted.append(f"YoY Change: {analytics_data.get('yoy_change', 'N/A')}")

        return "\n".join(formatted)

    def _extract_reasoning(self, response_text: str) -> str:
        """Extract the reasoning section from the response"""
        # Simple extraction - can be improved with regex or parsing
        lines = response_text.split("\n")
        reasoning_lines = []
        in_reasoning = False

        for line in lines:
            if "reasoning" in line.lower() or "because" in line.lower():
                in_reasoning = True
            if in_reasoning:
                reasoning_lines.append(line)
                if len(reasoning_lines) >= 3:
                    break

        return " ".join(reasoning_lines[:2]) if reasoning_lines else "See full answer above"
