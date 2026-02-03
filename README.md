Simplified Trading Bot (Binance Futures Testnet)



Hi there! This is a lightweight Python command-line application designed to interact with the Binance Futures Testnet. It allows you to place Buy and Sell orders (both Market and Limit) directly from your terminal, with a strong focus on safety, validation, and transparent logging.



I built this project to demonstrate a clean separation between the user interface (CLI) and the core trading logic (API Client).



Features at a Glance:



* Order Support: Place MARKET and LIMIT orders effortlessly.
* Dual-Side Trading: Supports both BUY (Long) and SELL (Short) positions.
* Safety First: Includes input validation to catch errors before they reach the exchange (e.g., preventing negative quantities or missing prices).
* Transparent Logging: Every action is recorded. Technical details (API requests/responses) are saved to a log file, keeping your terminal clean and readable.
* Secure: API credentials are loaded from environment variables, never hard-coded.



Setup Steps:



Follow these steps to get the bot running on your local machine.



1\. Prerequisites

You will need Python 3.x installed.

A Binance Futures Testnet account. If you don't have one? Log in to \[testnet.binancefuture.com](https://testnet.binancefuture.com) with your regular Binance account to generate API keys.



2\. Installation

Open your terminal (Command Prompt or PowerShell) and navigate to the project folder.



Install the required libraries:

pip install -r requirements.txt



How To Run Examples:



The bot uses a simple command-line interface. You interact with it by running python cli.py followed by your order details.



Example 1: Place a Market Buy Order

Scenario: You want to buy 0.002 BTC immediately at the current market price.



python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.002



Example 2: Place a Limit Sell Order

Scenario: You want to sell 0.002 BTC, but only if the price hits $95,000.



python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.002 --price 95000



The next step is Validation:

The bot checks if your numbers make sense (e.g., quantity > 0).

Execution: It sends the request to Binance Testnet.

Feedback: You will see a clear summary in the terminal (Order ID, Status, Average Price).

Logging: A detailed log entry is saved in the logs/ folder for your records.



Assumptions \& Notes:

* Testnet Only: This bot is hard-coded to use the Binance Testnet. It will not use real funds on the main exchange.
* USDT-Margined: The code assumes we are trading USDT-margined futures (standard for most crypto trading).
* Currency: The quantity parameter refers to the amount of the crypto asset (e.g., 0.001 BTC), not the USDT value.
* Time in Force: For Limit orders, the Time In Force (TIF) is automatically set to GTC (Good Till Cancelled).
