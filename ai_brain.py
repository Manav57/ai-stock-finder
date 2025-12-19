def ai_summary(info, price_pred, sentiment):
    summary = f"""
Company: {info.get('longName')}
Sector: {info.get('sector')}
Market Cap: {info.get('marketCap')}

AI Prediction:
• Expected Price: {round(price_pred,2)}
• Market Sentiment: {"Positive" if sentiment>0 else "Negative"}

AI Opinion:
This stock looks {"bullish" if sentiment>0 else "risky"} based on current data.
"""
    return summary
