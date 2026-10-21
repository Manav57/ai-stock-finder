<div align="center">

# 📈 AI Stock Finder

**Type a company name and get one year of price action, technical indicators, a Random Forest price estimate, news sentiment, and a plain-English risk read — straight in your terminal.**

![Status](https://img.shields.io/badge/Status-Educational%20Research-blueviolet?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Data](https://img.shields.io/badge/Data-Yahoo%20Finance-6001D2?style=for-the-badge&logo=yahoo&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-RandomForest-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)
![PRs](https://img.shields.io/badge/PRs-Welcome-brightgreen?style=for-the-badge&logo=git&logoColor=white)

</div>

---

<p align="center">
  <a href="#-overview">Overview</a> •
  <a href="#-features">Features</a> •
  <a href="#%EF%B8%8F-architecture">Architecture</a> •
  <a href="#-how-the-decision-is-made">Decision Logic</a> •
  <a href="#-tech-stack">Tech Stack</a> •
  <a href="#-quick-start">Quick Start</a> •
  <a href="#-project-structure">Structure</a> •
  <a href="#%EF%B8%8F-disclaimer">Disclaimer</a>
</p>

---

## 🎯 Overview

Screening a stock usually means opening a charting site, eyeballing a moving average, guessing at momentum, and reading three headlines. **AI Stock Finder** compresses that loop into one prompt in the terminal: it resolves a fuzzy company name into a real ticker, pulls a year of daily data, computes trend indicators, fits a regression model, scores sentiment, and returns a single readable verdict.

It matters for two reasons. First, it is a complete, readable example of a **hybrid pipeline** — a numeric model for the estimate, deterministic rules for the interpretation, and a template layer for the explanation — the same shape used in real research tooling, at a size you can read in one sitting. Second, it is deliberately honest: every number it prints is traceable to a line of code, and it makes no claim to predictive accuracy.

> Built as a final-year engineering project. It is a teaching artifact, not a trading system.

---

## ✨ Features

- 🔍 **Fuzzy name → ticker resolution** — `stock_search.resolve_stock()` maps common names (`tatasteel`, `reliance`, `infosys`, `apple`, …) and then probes `.NS` (NSE), `.BO` (BSE), and the bare symbol in that order, validating each with a 5-day `yfinance` download.
- 📊 **Real market data, no scraping** — `stock_data.get_stock_data()` returns one year of daily OHLCV plus the `Ticker.info` profile via `yfinance`.
- 📈 **Technical indicators from scratch** — `indicators.add_indicators()` computes `MA20`, `MA50`, and a 14-period `RSI` using rolling means and drops incomplete rows.
- 🤖 **Random Forest price estimate** — `prediction_ai.predict_price()` fits `RandomForestRegressor` on `Open, High, Low, Volume, MA20, MA50, RSI` to predict `Close`.
- 📰 **Sentiment scoring with NLTK VADER** — `sentiment_ai.sentiment_from_news()` averages the VADER `compound` score across a list of headlines.
- 🧠 **Reasoning layer with an explicit decision** — `llm_reasoning.llm_reasoning()` converts RSI and sentiment into a trend label, a risk level, and a `BUY` / `SELL` / `HOLD` call, then renders a formatted explanation.
- 🏢 **Company context** — `ai_brain.ai_summary()` prints name, sector, and market cap next to the prediction and sentiment.
- 🖥️ **Zero-infrastructure CLI** — `main.py` is a single interactive script; no server, no database, no API key.

---

## 🏗️ Architecture

```mermaid
flowchart TD
    A["User input<br/>company name or ticker"] --> B["stock_search.resolve_stock()<br/>name map → .NS / .BO / US probe"]
    B -->|"resolved symbol"| C["stock_data.get_stock_data()<br/>yfinance · 1y daily OHLCV + info"]
    C --> D["indicators.add_indicators()<br/>MA20 · MA50 · RSI(14)"]
    D --> E["prediction_ai.predict_price()<br/>RandomForestRegressor → Close"]
    C --> F["sentiment_ai.sentiment_from_news()<br/>NLTK VADER compound mean"]
    D --> G["llm_reasoning.llm_reasoning()<br/>RSI + sentiment → trend / risk / call"]
    E --> G
    F --> G
    G --> H["Console output<br/>price · sentiment · decision · reason"]
    C --> I["ai_brain.ai_summary()<br/>company profile + opinion"]
    E --> I
    F --> I
```

`main.py` is a straight line through seven calls, and the two halves of the pipeline run independently: the **numeric half** (`indicators` → `prediction_ai`) produces a price, while the **interpretive half** (`sentiment_ai` → `llm_reasoning`) turns indicators and sentiment into language and a decision. `ai_brain.ai_summary()` then re-frames the same numbers as a company profile. Nothing is persisted and nothing is scheduled — one input, one report, exit.

---

## 🧭 How the Decision Is Made

The reasoning module is a **transparent rule engine**, not a language model. These are the exact thresholds from `llm_reasoning.py`:

| Signal | Condition | Result |
| :--- | :--- | :--- |
| RSI | `< 30` | Oversold (potential upward reversal) · risk **Low** |
| RSI | `> 70` | Overbought (possible correction) · risk **High** |
| RSI | otherwise | Healthy trend · risk **Medium** |
| Sentiment | `> 0.3` | Strong Positive Sentiment |
| Sentiment | `< -0.3` | Strong Negative Sentiment |
| Sentiment | otherwise | Neutral Sentiment |
| Call | `sentiment > 0 and rsi < 70` | **BUY** |
| Call | `rsi > 70 or sentiment < 0` | **SELL** |
| Call | otherwise | **HOLD** |

Because the logic is deterministic, the same inputs always produce the same explanation — useful for demos and vivas, and easy to audit.

---

## 🧰 Tech Stack

| Layer | Library / Tool | Used in |
| :--- | :--- | :--- |
| Market data | `yfinance` (Yahoo Finance) | `stock_search.py`, `stock_data.py` |
| Dataframes | `pandas`, `numpy` | `indicators.py`, `prediction_ai.py` |
| Model | `scikit-learn` — `RandomForestRegressor` | `prediction_ai.py` |
| NLP | `nltk` — `SentimentIntensityAnalyzer` (VADER) | `sentiment_ai.py` |
| Interface | Python CLI (`input()` / `print()`) | `main.py` |

> `requirements.txt` also lists `tensorflow`, but no module in this repository imports it — the current predictor is scikit-learn only.

---

## 🚀 Quick Start

```bash
# 1. Clone
git clone https://github.com/Manav57/ai-stock-finder.git
cd ai-stock-finder

# 2. Create and activate a virtual environment
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run
python main.py
```

Illustrative session — the numbers depend entirely on the ticker and the day you run it:

```
🔍 Enter Stock Name or Symbol: tata steel
✅ Stock Detected: TATASTEEL.NS

📊 ML Predicted Price: <model output>
📰 Sentiment Score: <VADER compound mean>
🧠 ChatGPT + Gemini Analysis
...
📌 FINAL AI DECISION: BUY | SELL | HOLD
```

**Environment variables:** none. The code contains no `os.getenv` / `os.environ` reads and no LLM SDK calls, so there is no API key to configure.

**First run:** `sentiment_ai.py` calls `nltk.download('vader_lexicon')` at import time, so the initial launch needs network access to fetch the lexicon. Subsequent runs use the local cache.

**Input behaviour:** symbols are validated against Yahoo Finance. If a ticker returns no history on all three suffixes, the script prints `❌ Stock not found` and exits.

---

## 📁 Project Structure

```
ai-stock-finder/
├── main.py              # Entry point: prompts, calls each stage, prints the report
├── stock_search.py      # Name → symbol mapping + NSE/BSE/US validation probes
├── stock_data.py        # yfinance wrapper: 1y history + Ticker.info
├── indicators.py        # MA20, MA50, RSI(14); drops warm-up NaNs
├── prediction_ai.py     # RandomForestRegressor on OHLCV + indicators → Close
├── sentiment_ai.py      # NLTK VADER compound score, averaged over headlines
├── llm_reasoning.py     # Rule-based trend/risk/decision + explanation template
├── ai_brain.py          # Company profile summary from Ticker.info
└── requirements.txt      # Runtime dependencies
```

---

## ⚠️ Disclaimer

**This is a research and educational tool, not financial advice.** It is not a recommendation, solicitation, or offer to buy or sell any security. Do your own research and consult a licensed professional before making investment decisions.

Known limitations, stated plainly:

- **The prediction is an in-sample fit.** `predict_price()` fits the Random Forest on the full dataframe and then predicts the last row of that same dataframe. There is no train/test split and no accuracy figure in this repository — treat the output as a smoothed trend estimate, not a forecast.
- **Sentiment is not live.** `main.py` passes two hardcoded example headlines to `sentiment_from_news()`; no news API is queried.
- **"ChatGPT + Gemini" describes the output style, not an integration.** `llm_reasoning.py` is a deterministic rule engine with a templated explanation. No external model is called.
- Market volatility and sudden macro events are outside this pipeline's scope entirely.

---

## 🤝 Contributing

Contributions are welcome — issues and pull requests alike.

1. Fork the repository and create a branch: `git checkout -b feature/your-idea`
2. Keep changes scoped to one module and matching the existing style.
3. If you touch the prediction stage, describe the validation method in the PR — a holdout split would be a genuinely valuable addition.
4. Open the pull request with a short description of what changed and why.

---

<div align="center">

**⭐ If you find this project useful, consider giving it a star!**

[github.com/Manav57/ai-stock-finder](https://github.com/Manav57/ai-stock-finder)

</div>
