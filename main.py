from stock_search import resolve_stock
from stock_data import get_stock_data
from indicators import add_indicators
from sentiment_ai import sentiment_from_news
from prediction_ai import predict_price
from ai_brain import ai_summary
from llm_reasoning import llm_reasoning

# 🔍 User input
stock_name = input("🔍 Enter Stock Name or Symbol: ")

# 🧠 Smart stock detection
symbol = resolve_stock(stock_name)

if symbol is None:
    print("❌ Stock not found. Please try another name.")
    exit()

print(f"✅ Stock Detected: {symbol}")

# 📊 Fetch data
df, info = get_stock_data(symbol)

if df.empty:
    print("❌ No historical data available.")
    exit()

# 📈 Indicators
df = add_indicators(df)

# 📰 News sentiment
news = [
    "Company reports strong quarterly growth",
    "Investors optimistic about future outlook"
]
sentiment = sentiment_from_news(news)

# 🤖 ML Prediction
prediction = predict_price(df)

# 🧠 ChatGPT + Gemini Reasoning
analysis = llm_reasoning(
    stock=symbol,
    predicted_price=prediction,
    rsi=df['RSI'].iloc[-1],
    sentiment=sentiment
)

# 📤 OUTPUT
print("\n📊 ML Predicted Price:", round(prediction, 2))
print("📰 Sentiment Score:", round(sentiment, 2))
print(analysis["explanation"])

# 🏢 Company summary
summary = ai_summary(info, prediction, sentiment)
print(summary)
