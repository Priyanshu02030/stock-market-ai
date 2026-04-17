from flask import Flask, render_template, jsonify, request
from flask_cors import CORS
from ml.utils import get_gainers_losers, get_stock_data
from ml.model import predict_stock_price
from ml.sentiment import get_sentiment, get_market_news
import yfinance as yf

app = Flask(__name__)
CORS(app)

# --- Pages ---
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/prediction')
def prediction():
    return render_template('predict.html')

@app.route('/ticker')
def ticker_details():
    return render_template('ticker.html')

@app.route('/team')
def team():
    return render_template('team.html')

@app.route('/tools')
def tools():
    return render_template('tools.html')

# --- API Routes ---
@app.route('/api/gainers-losers')
def api_gainers_losers():
    try:
        gainers, losers, indices = get_gainers_losers()
        return jsonify({'gainers': gainers, 'losers': losers, 'indices': indices})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/news')
def api_news():
    try:
        data = get_market_news()
        return jsonify(data)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/predict', methods=['POST'])
def api_predict():
    data = request.json
    ticker = data.get('ticker')
    days = int(data.get('days', 7))
    
    if not ticker:
        return jsonify({'error': 'Ticker is required'}), 400
        
    try:
        # Get Predictions
        result = predict_stock_price(ticker, days)
        
        if result is None:
             return jsonify({'error': 'Could not predict. Check ticker or data availability.'}), 400
             
        # Get Sentiment
        sentiment_score, headlines = get_sentiment(ticker)
        
        return jsonify({
            'ticker': ticker,
            'predictions_lstm': result['predictions_lstm'],
            'predictions_rf': result['predictions_rf'],
            'history': result['history'],
            'sentiment': sentiment_score,
            'headlines': headlines
        })
    except Exception as e:
        import traceback
        traceback.print_exc()
        print(f"Prediction error: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/ticker-info/<symbol>')
def api_ticker_info(symbol):
    try:
        stock = yf.Ticker(symbol)
        info = stock.info
        
        # Get OHLC data (last 30 days for chart)
        hist = stock.history(period="1mo")
        ohlc = []
        for date, row in hist.iterrows():
            ohlc.append({
                'date': date.strftime('%Y-%m-%d'),
                'open': row['Open'],
                'high': row['High'],
                'low': row['Low'],
                'close': row['Close']
            })
            
        return jsonify({
            'symbol': symbol,
            'name': info.get('longName', symbol),
            'sector': info.get('sector', 'N/A'),
            'summary': info.get('longBusinessSummary', 'N/A'),
            'fiftyTwoWeekHigh': info.get('fiftyTwoWeekHigh'),
            'fiftyTwoWeekLow': info.get('fiftyTwoWeekLow'),
            'ohlc': ohlc
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', debug=True)
