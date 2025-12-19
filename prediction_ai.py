import numpy as np
from sklearn.ensemble import RandomForestRegressor

def predict_price(df):
    X = df[['Open','High','Low','Volume','MA20','MA50','RSI']]
    y = df['Close']

    model = RandomForestRegressor()
    model.fit(X, y)

    return model.predict(X.iloc[-1:].values)[0]
