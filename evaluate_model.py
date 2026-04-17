import numpy as np
import pandas as pd
from ml.utils import get_stock_data, prepare_data
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense, Dropout
from sklearn.metrics import mean_squared_error, mean_absolute_error
import math
import os

# Replicating the new architecture from ml/model.py
def create_lstm_model(input_shape):
    model = Sequential()
    model.add(LSTM(64, return_sequences=True, input_shape=input_shape))
    model.add(Dropout(0.2))
    model.add(LSTM(64, return_sequences=False))
    model.add(Dropout(0.2))
    model.add(Dense(32))
    model.add(Dense(1))
    model.compile(optimizer='adam', loss='mean_squared_error')
    return model

def evaluate_model(ticker='AAPL'):
    print(f"Evaluating model for {ticker}...")
    # Fetch 5 years of data as per new utils.py default (though we specify it here to be sure)
    df = get_stock_data(ticker, period="5y")
    if df is None:
        print("Failed to fetch data.")
        return

    x_train, y_train, scaler = prepare_data(df)
    
    if x_train is None:
        print("Not enough data.")
        return

    # Split into train/test (80/20)
    training_data_len = int(len(x_train) * 0.8)
    x_train_data = x_train[:training_data_len]
    y_train_data = y_train[:training_data_len]
    x_test_data = x_train[training_data_len:]
    y_test_data = y_train[training_data_len:]

    print(f"Training data shape: {x_train_data.shape}")
    print(f"Test data shape: {x_test_data.shape}")

    # Train a fresh model for evaluation with new parameters
    model = create_lstm_model((x_train_data.shape[1], 1))
    print("Training model (50 epochs, batch_size=32)... This may take a minute.") 
    model.fit(x_train_data, y_train_data, batch_size=32, epochs=50, verbose=0)

    # Predict
    predictions = model.predict(x_test_data, verbose=0)
    
    # Inverse transform
    predictions = scaler.inverse_transform(predictions)
    y_test_real = scaler.inverse_transform(y_test_data.reshape(-1, 1))

    # Calculate metrics
    rmse = math.sqrt(mean_squared_error(y_test_real, predictions))
    mae = mean_absolute_error(y_test_real, predictions)
    
    print(f"\nResults for {ticker}:")
    print(f"RMSE: {rmse:.2f}")
    print(f"MAE: {mae:.2f}")
    print(f"Mean Price in Test Set: {np.mean(y_test_real):.2f}")
    print(f"Error Percentage: {(mae / np.mean(y_test_real)) * 100:.2f}%")

if __name__ == "__main__":
    evaluate_model()
