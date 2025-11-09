# 🧠 Orion - Enterprise Reasoning Layer

A unified reasoning platform that connects ERPs, CRMs, data warehouses, and analytics tools into one coherent "thinking fabric." Orion interprets relationships between data, context, and intent to help organizations make faster, better, traceable decisions.

## 🎯 Vision

Modern enterprises suffer from **decision latency** — every team has its own tools, definitions, and dashboards. Executives can't easily ask, "Why is margin down?" or "What should we do about it?" without pulling from 10 systems.

**Orion solves this** by:
- 🔗 Connecting to existing systems (ERP, CRM, HR, Finance, Analytics)
- 📚 Mapping data into a unified semantic graph (shared vocabulary)
- 🤖 Enabling natural-language reasoning ("Why is Q4 pipeline slower in EMEA?")
- 💡 Suggesting actions and routing approved updates back into systems

## 🏗️ MVP Architecture

```
┌─────────────────────────────────────────────────────────┐
│                  Frontend (Next.js + React)             │
│            Natural Language Q&A Chat Interface           │
└────────────────────────┬────────────────────────────────┘
                         │ (HTTP/API)
┌────────────────────────▼────────────────────────────────┐
│              Backend (FastAPI + Python)                 │
│  ┌──────────────────────────────────────────────────┐   │
│  │ LangChain + GPT-4 Reasoning Engine               │   │
│  │ (Interprets relationships, provides insights)    │   │
│  └──────────────────────────────────────────────────┘   │
└────────────────────────┬────────────────────────────────┘
         ┌──────────────┼──────────────┐
         │              │              │
    ┌────▼──┐      ┌────▼──┐      ┌──▼──────┐
    │HubSpot│      │NetSuite│      │Database │
    │ (CRM) │      │ (ERP)  │      │(Semantic)
    └───────┘      └────────┘      └─────────┘
```

## 📋 Project Structure

```
Orion-Demo/
├── frontend/                    # React + Next.js
│   ├── app/
│   │   ├── layout.js           # Root layout
│   │   ├── page.js             # Q&A chat interface
│   │   └── globals.css         # Styling
│   ├── components/             # React components
│   ├── package.json
│   └── next.config.js
│
├── backend/                     # FastAPI + Python
│   ├── main.py                 # FastAPI entry point
│   ├── config.py               # Configuration
│   ├── integrations/
│   │   ├── data_loader.py      # Orchestrate data sources
│   │   ├── hubspot_connector.py # HubSpot CRM API
│   │   ├── netsuite_connector.py # NetSuite ERP API
│   │   └── mock_data.py        # Demo mock data
│   ├── reasoning/
│   │   └── engine.py           # LangChain reasoning engine
│   ├── models/                 # SQLAlchemy models
│   ├── requirements.txt
│   └── .env.example
│
├── database/
│   └── schema.sql              # PostgreSQL semantic schema
│
├── .env.example                # Configuration template
└── README.md
```

## 🚀 Quick Start

### Prerequisites
- Node.js 16+ (for frontend)
- Python 3.9+ (for backend)
- PostgreSQL (for semantic database)
- OpenAI API key (for reasoning engine)

### 1. Clone & Setup

```bash
git clone <repo-url>
cd Orion-Demo
```

### 2. Environment Setup

```bash
cp .env.example .env
# Edit .env with your credentials:
# - OPENAI_API_KEY: Your OpenAI API key
# - HUBSPOT_API_KEY: HubSpot CRM private app token
# - NETSUITE_*: NetSuite credentials
# - DATABASE_URL: PostgreSQL connection string
```

### 3. Backend Setup

```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

Initialize the database:

```bash
psql -U <username> -d orion -f ../database/schema.sql
```

Start the FastAPI server:

```bash
python main.py
# API will be available at http://localhost:8000
# Docs available at http://localhost:8000/docs
```

### 4. Frontend Setup

```bash
cd frontend
npm install
npm run dev
# Frontend will be available at http://localhost:3000
```

### 5. Try the MVP Demo

Open http://localhost:3000 and ask:

```
"Why is revenue down this month?"
```

The system will:
1. Fetch data from HubSpot (CRM) and NetSuite (ERP)
2. Build semantic relationships between customers, regions, and revenue
3. Use GPT-4 with LangChain to reason across the data
4. Return a natural-language answer with transparent reasoning

## 🔌 API Endpoints

### Query Processing
- `POST /api/query` - Process natural language query
  - Request: `{"query": "Why is revenue down?"}`
  - Response: `{"answer": "...", "reasoning": "...", "sources": [...]}`

### Data Integration
- `GET /api/sources` - List connected data sources
- `GET /api/semantic-model` - View the semantic graph structure

### Health
- `GET /health` - Service health check

## 📊 Semantic Model

Orion unifies data through a semantic graph:

**Entities:** Customer, Region, Revenue, Pipeline, OrderStatus
**Relationships:**
- Customer → generates → Revenue
- Region → contains → Customer
- Customer → has → Pipeline

This allows the reasoning engine to understand context and relationships automatically.

## 🧠 Reasoning Engine

Built with:
- **LangChain**: Orchestration framework for LLM workflows
- **GPT-4**: Core reasoning model
- **Custom Prompts**: Business-specific context and logic

The engine:
1. Interprets the natural language query
2. Identifies relevant entities and metrics
3. Fetches correlated data from connected systems
4. Reasons about relationships and patterns
5. Generates human-readable insights with reasoning chains

## 🔐 Development Notes

### MVP Features (Current)
- ✅ Connect 2 data sources (HubSpot + NetSuite)
- ✅ Semantic model linking entities
- ✅ Natural language Q&A interface
- ✅ Reasoning explanation
- ✅ Mock data for demo

### Next Phase
- Real API connections to HubSpot and NetSuite
- PostgreSQL semantic database integration
- Reasoning chain visualization
- Multi-turn conversations
- Action suggestions and approval workflows
- Audit logs and decision traceability

## 📝 Configuration

See `.env.example` for all available configuration options.

## 🤝 Contributing

1. Create a feature branch: `git checkout -b feature/your-feature`
2. Make your changes
3. Test thoroughly
4. Commit with clear messages
5. Push to the branch and create a PR

## 📚 Learn More

- [FastAPI Docs](https://fastapi.tiangolo.com/)
- [Next.js Docs](https://nextjs.org/docs)
- [LangChain Docs](https://docs.langchain.com/)
- [OpenAI API Docs](https://platform.openai.com/docs)

---

**Orion**: Turning fragmented enterprise data into unified business intelligence.
