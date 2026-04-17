# Stock Market Price Prediction App

A full-stack web application for stock market price prediction using Machine Learning (LSTM) and Sentiment Analysis (VADER).

## Features
- **Price Prediction**: Predict future stock prices using LSTM neural networks.
- **Sentiment Analysis**: Analyze news headlines to gauge market sentiment.
- **Top Gainers/Losers**: View top performing and underperforming stocks.
- **Interactive Charts**: Visualize historical data and predictions.
- **Modern UI**: Clean, responsive dark-mode interface.

## Prerequisites
- Python 3.8+
- pip

## Installation

1.  **Clone the repository** (if applicable) or navigate to the project directory.

2.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

## Running the Application

1.  **Start the Flask server**:
    ```bash
    python app.py
    ```

2.  **Open your browser** and go to:
    `http://127.0.0.1:5000`

## Project Structure
- `app.py`: Main Flask application.
- `ml/`: Machine Learning modules.
    - `model.py`: LSTM model logic.
    - `sentiment.py`: VADER sentiment analysis.
    - `utils.py`: Data fetching and preprocessing.
- `static/`: Static assets (CSS, JS).
- `templates/`: HTML templates.

## Usage
- **Home**: Check top gainers and losers.
- **Predict**: Enter a ticker symbol (e.g., AAPL) and number of days to predict future prices.
- **Ticker Details**: Click on any stock to see detailed info and charts.
- **Team**: Meet the developers.

## Notes
- The first prediction for a new ticker might take a few seconds as the model needs to be trained.
- Subsequent predictions for the same ticker will be faster as the model is saved.
