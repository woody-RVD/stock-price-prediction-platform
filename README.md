# Stock Price Prediction Web Platform

Capstone project (CSIT321) for the Bachelor of Computer Science at the University of Wollongong, taught at SIM in Singapore. Built by a team of five from April to September 2024.

Users can look up a stock, ask for a price forecast from one of three models (LSTM, GRU, or Prophet), and rate and discuss stocks with other users.

## My part

- Worked on the LSTM forecasting model (`machineLearningModel/LSTM_Model.py`)
- Built the backend that sends a user's request to the models and stores the results in MySQL
- Built the main page, account page, and comment features
- Wrote the requirements documents and UML diagrams

My teammates built the rest.

## How the code is organised

| Folder or file | What it does |
| --- | --- |
| `app.py` | Flask routes |
| `Control/` | Controllers for free, premium, and admin users |
| `Entity/` | Reads and writes MySQL tables |
| `machineLearningModel/` | LSTM (Keras), GRU (PyTorch), and Prophet models |
| `templates/`, `static/` | Web pages and images |
| `databaseScript.sql` | Creates the tables |
| `config.py` | Reads keys and database settings from the environment |

The LSTM model takes the last 60 days of adjusted closing prices and predicts one day at a time, feeding each prediction back in for the next day.

## Running it

You need Python 3.11 and MySQL.

1. Install the packages: `pip install -r requirements.txt`
2. Create a database and run `databaseScript.sql` in it
3. Copy `.env.example` to `.env` and fill in your database login and API keys
4. Start the app: `python app.py`

Stock prices come from Yahoo Finance through `yfinance` and need no key. You need your own keys for:

- Marketaux: news and similar stocks
- Alpha Vantage: stock search, and the interest rates used by the Prophet model
- Brevo: verification and notification emails

## About this copy

This is a cleaned copy of our team repository. I moved the keys and passwords out of the code, so it does not include the original commit history.

This was a student project. The forecasts are not financial advice.
