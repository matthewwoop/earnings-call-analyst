# Earnings Call Analyst Agent

A single-agent system that takes a stock ticker, searches the web for recent earnings call coverage, and returns a structured analysis report.

## Stack

- **Language:** Python 3.12
- **Model:** `claude-sonnet-4-5`
- **Tool:** Anthropic native web search
- **Output:** Structured JSON + formatted terminal report

## Setup

```bash
git clone https://github.com/your-username/earnings-call-analyst.git
cd earnings-call-analyst
uv sync
export ANTHROPIC_API_KEY=your_key_here
```

## Usage

```bash
uv run agent.py COIN
```

## Sample Output

```
s@MBP:~/dev/earnings-call-analyst (main) % uv run agent.py COIN

====================================================
  EARNINGS CALL ANALYSIS — COIN
====================================================

Company:          Coinbase Global, Inc.
Ticker:           COIN
Reporting Period: Q1 2026
Sentiment:        NEGATIVE

FINANCIAL METRICS
-----------------
Revenue:          $1.41B
EPS:              -$1.49
Guidance:         Q2 subscription and services revenue expected $565M-$645M; Technology & G&A expenses $820M-$870M; Sales & marketing $200M-$300M; Restructuring costs $50M-$60M in Q2

MANAGEMENT COMMENTARY
----------------------
  • Our market share has grown roughly 5x since Q1 2023. When conditions are difficult, people go to where they trust
  • We're trying to diversify the things that people can trade so that as markets shift, we'll always have something that people want to trade
  • Coinbase is at the center of the agent economy - USDC and Base are powering the majority of on-chain stablecoin transactions for AI agents
  • 12th consecutive quarter of net native unit inflows despite asset prices being down

RISKS
-----
  • Crypto market cap and trading volumes both down more than 20% quarter-over-quarter
  • Volatility in long-tail assets at historic lows leading to depressed spot trading volumes
  • Transaction revenue weakness with spot trading volumes down 37% and institutional down 27%
  • Legislative uncertainties related to the CLARITY Act and stablecoin rewards program
  • Operating margin negative 1.5%, a sharp drop from positive 34.7% in Q1 2025

====================================================
RAW JSON
====================================================
{
  "company_name": "Coinbase Global, Inc.",
  "ticker": "COIN",
  "reporting_period": "Q1 2026",
  "financial_metrics": {
    "revenue": "$1.41B",
    "eps": "-$1.49",
    "forward_guidance": "Q2 subscription and services revenue expected $565M-$645M; Technology & G&A expenses $820M-$870M; Sales & marketing $200M-$300M; Restructuring costs $50M-$60M in Q2"
  },
  "management_commentary": [
    "Our market share has grown roughly 5x since Q1 2023. When conditions are difficult, people go to where they trust",
    "We're trying to diversify the things that people can trade so that as markets shift, we'll always have something that people want to trade",
    "Coinbase is at the center of the agent economy - USDC and Base are powering the majority of on-chain stablecoin transactions for AI agents",
    "12th consecutive quarter of net native unit inflows despite asset prices being down"
  ],
  "risks": [
    "Crypto market cap and trading volumes both down more than 20% quarter-over-quarter",
    "Volatility in long-tail assets at historic lows leading to depressed spot trading volumes",
    "Transaction revenue weakness with spot trading volumes down 37% and institutional down 27%",
    "Legislative uncertainties related to the CLARITY Act and stablecoin rewards program",
    "Operating margin negative 1.5%, a sharp drop from positive 34.7% in Q1 2025"
  ],
  "sentiment": "negative"
}
```