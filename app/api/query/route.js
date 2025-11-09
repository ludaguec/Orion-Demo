import { reasonAboutQuery, enhanceWithOpenAI } from "@/lib/mockData";

export async function POST(request) {
  try {
    const { query } = await request.json();

    if (!query || typeof query !== "string" || query.trim().length === 0) {
      return new Response(
        JSON.stringify({ error: "Query is required" }),
        { status: 400, headers: { "Content-Type": "application/json" } }
      );
    }

    // Get deterministic reasoning from mock data
    const reasoning = await reasonAboutQuery(query.trim());

    // Optionally enhance with OpenAI if API key is available
    const openaiKey = process.env.OPENAI_API_KEY;
    if (openaiKey) {
      reasoning.answer = await enhanceWithOpenAI(
        reasoning.answer,
        openaiKey
      );
    }

    return new Response(JSON.stringify(reasoning), {
      status: 200,
      headers: { "Content-Type": "application/json" },
    });
  } catch (error) {
    console.error("Error in /api/query:", error);
    return new Response(
      JSON.stringify({ error: "Failed to process query" }),
      { status: 500, headers: { "Content-Type": "application/json" } }
    );
  }
}
