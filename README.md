# Orion Demo

A simple MVP demonstrating Orion's core concept: asking natural language questions across enterprise data.

## What is Orion?

Orion turns fragmented enterprise data (CRM, ERP, finance) into unified business intelligence. Instead of pulling reports from 10 different systems, you ask one question:

"Why is revenue down this month?"

Orion connects your data sources, correlates the information, and delivers clear answers with transparent reasoning.

## What's in this demo?

This is a single Next.js app with:

- Simple chat interface
- Mock data from "NetSuite" (financial) and "HubSpot" (sales)
- API that reasons about the mock data
- Optional OpenAI integration to refine answers

The demo works completely without OpenAI. It uses deterministic logic to answer questions about revenue trends, pipeline health, and regional performance.

## Running locally

### Prerequisites

- Node.js 16 or higher
- npm

### Steps

1. Clone the repo and install dependencies:

```bash
npm install
```

2. (Optional) Create a `.env.local` file with your OpenAI API key:

```bash
echo "OPENAI_API_KEY=sk-your-key-here" > .env.local
```

3. Start the dev server:

```bash
npm run dev
```

4. Open http://localhost:3000 in your browser.

5. Try asking: "Why is revenue down this month?"

The app works great without OpenAI. If you add an API key, Orion will refine its answer using GPT.

## Deploying to Vercel

1. Push your code to GitHub

2. Go to https://vercel.com and connect your repo

3. In project settings, add environment variable (optional):
   - Key: `OPENAI_API_KEY`
   - Value: your OpenAI API key

4. Deploy. Vercel will auto-deploy on every push.

5. Get a public URL instantly.

## How it works

### The API route: `/api/query`

Located at `app/api/query/route.js`, this endpoint:

1. Receives a natural language question (e.g., "Why is revenue down?")
2. Uses mock data from `lib/mockData.js` (NetSuite revenue, HubSpot pipeline)
3. Applies deterministic reasoning logic based on the question
4. Returns:
   - `answer`: A concise explanation (1-2 sentences)
   - `reasoning`: 3-5 bullet points with supporting data
   - `sources`: List of data sources used

If an OpenAI key is present, the answer is optionally refined for better wording.

### The mock data

**NetSuite (ERP):**
- Revenue by month, region, product
- Top customers

**HubSpot (CRM):**
- Pipeline by deal stage
- Win rates by region
- Lost deals by reason

### The reasoning

The API uses simple, pattern-based logic:

- If the query mentions "revenue" or "down", it analyzes regional performance, product mix, and pipeline shifts
- If it mentions "pipeline", it looks at deal stages and conversion rates
- If it mentions "Europe" or regions, it compares regional metrics

All logic is in `lib/mockData.js`. You can extend it by adding more mock data or patterns.

## Example query

**Question:** "Why is revenue down this month?"

**Response:**

"May revenue is down 7.2% from April due to three factors: (1) Europe region weakness with 55% win rate vs 65% in North America, indicating competitive pressure, (2) Enterprise segment down 15% - likely budget freezes from economic uncertainty, (3) 2 major deals totaling ~100k pushed to June based on customer procurement delays."

Reasoning includes specific metrics, data sources, and actionable context.

## Project structure

```
Orion-Demo/
├── app/
│   ├── api/query/route.js     # API endpoint (receives queries, returns answers)
│   ├── page.js                 # Chat UI
│   ├── layout.js               # HTML wrapper
│   └── globals.css             # Styling
├── lib/
│   └── mockData.js             # Mock NetSuite + HubSpot data and reasoning logic
├── package.json
└── .env.example                # Environment variables template
```

## Customization

### Add more mock data

Edit `lib/mockData.js`:

```javascript
export const mockData = {
  netsuite: {
    // Add your data here
  },
  hubspot: {
    // Add your data here
  },
};
```

### Modify reasoning logic

In `lib/mockData.js`, the `reasonAboutQuery()` function contains the reasoning patterns. Add new conditions to handle different question types:

```javascript
if (queryLower.includes("your-keyword")) {
  return {
    answer: "Your answer here",
    reasoning: ["Point 1", "Point 2"],
    sources: ["NetSuite", "HubSpot"],
  };
}
```

### Use a different LLM

Replace OpenAI with another provider in `lib/mockData.js`, `enhanceWithOpenAI()` function.

## Questions?

Try these examples:

- "Why is revenue down this month?"
- "How is our pipeline looking?"
- "What about Europe?"
- "Which products are performing well?"

## What's next?

Real Orion would:

- Connect real HubSpot and NetSuite APIs
- Store data in a semantic database
- Support multi-turn conversations
- Suggest actions
- Track decision history

This demo is a lightweight prototype. It proves the core concept: unified reasoning across fragmented data.

---

**Orion**: Turning fragmented enterprise data into unified business intelligence.
