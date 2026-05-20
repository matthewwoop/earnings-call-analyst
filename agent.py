import argparse
import json

from dotenv import load_dotenv
import anthropic

load_dotenv()

client = anthropic.Anthropic()

web_search_tool = {
    "type": "web_search_20250305",
    "name": "web_search"
}

SYSTEM_PROMPT = """
You are a financial analyst assistant specializing in earnings call analysis.

When given a stock ticker, you must use the web search tool to find information about the company's most recent earnings call.

Search for the earnings call transcript, press release, and analyst coverage.

You must return your analysis as a single, valid JSON object with exactly these fields:
{
    "company_name": "Full company name",
    "ticker": "TICKER",
    "reporting_period": "e.g. Q1 2026",
    "financial_metrics": {
        "revenue": "e.g. $90.2B",
        "eps": "e.g. $1.65",
        "forward_guidance": "Brief summary of guidance provided"
    },
    "management_commentary": [
        "Key quote or theme 1",
        "Key quote or theme 2"
    ],
    "risks": [
        "Risk 1",
        "Risk 2"
    ],
    "sentiment": "positive | neutral | negative"
}

Rules:
- Return only the JSON object. No preamble, no explanation, no markdown fences.
- If earnings data is unavailable or the ticker is unrecognized, return a JSON object with a single field: {"error": "reason"}
- All fields are required unless returning an error object.
"""

def run_agent(ticker: str) -> dict:
    messages = [
        {"role": "user", "content": f"Analyze the most recent earnings call for {ticker}."}
    ]

    while True:
        response = client.messages.create(
            model="claude-sonnet-4-5",
            max_tokens=1024,
            system=SYSTEM_PROMPT,
            tools=[web_search_tool],
            messages=messages
        )

        if response.stop_reason == "end_turn":
            for block in response.content:
                if hasattr(block, "text"):
                    try:
                        text = block.text.strip()
                        if text.startswith("```"):
                            text = text.split("\n", 1)[1].rsplit("```", 1)[0].strip()
                        return json.loads(text)
                    except json.JSONDecodeError:
                        return {"error": f"Model returned malformed JSON: {block.text}"}

        elif response.stop_reason == "tool_use":
            messages.append({"role": "assistant", "content": response.content})

            tool_results = []
            for block in response.content:
                if block.type == "tool_use":
                    tool_results.append({
                        "type": "tool_result",
                        "tool_use_id": block.id,
                        "content": block.input.get("query", "")
                    })

            messages.append({"role": "user", "content": tool_results})

        else:
            return {"error": f"Unexpected stop reason: {response.stop_reason}"}

def render_report(data: dict) -> str:
    if "error" in data:
        return f"\nAgent error: {data['error']}\n"

    metrics = data.get("financial_metrics", {})

    return f"""
====================================================
  EARNINGS CALL ANALYSIS — {data.get("ticker")}
====================================================

Company:          {data.get("company_name")}
Ticker:           {data.get("ticker")}
Reporting Period: {data.get("reporting_period")}
Sentiment:        {data.get("sentiment", "").upper()}

FINANCIAL METRICS
-----------------
Revenue:          {metrics.get("revenue")}
EPS:              {metrics.get("eps")}
Guidance:         {metrics.get("forward_guidance")}

MANAGEMENT COMMENTARY
----------------------
{chr(10).join(f"  • {item}" for item in data.get("management_commentary", []))}

RISKS
-----
{chr(10).join(f"  • {item}" for item in data.get("risks", []))}

====================================================
RAW JSON
====================================================
{json.dumps(data, indent=2)}
"""

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Earnings Call Analyst Agent")
    parser.add_argument("ticker", type=str, help="Stock ticker symbol e.g. AAPL")
    parser.add_argument("--json", action="store_true", help="Output raw JSON only")
    args = parser.parse_args()

    result = run_agent(args.ticker.upper())

    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(render_report(result))