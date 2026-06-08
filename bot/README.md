# Trading Bot Assignment

This is a Python-based trading bot that interacts with the Binance API to execute trades.

## Setup Instructions
1. Install the required dependencies (if any).
2. Open `bot/client.py` and replace the placeholder API_KEY and API_SECRET with your own Binance Testnet credentials.

## How to run
Run the following command in your terminal:
`python cli.py --side BUY --type MARKET --qty 0.001`

## Note
The bot is currently configured to run on the **Binance Testnet**.

---

### 🤖 Agentic Capabilities & Future Roadmap
This project is built with a modular architecture, allowing it to transition from a manual bot to an autonomous AI agent.

* **Autonomous Execution:** The agent interacts with live markets autonomously, minimizing the need for manual oversight.
* **Modular Decision Engine:** The core logic is structured to easily swap the manual trigger for an AI-driven decision engine.

**Planned Future Enhancements:**
1. **Predictive Analytics:** Integrating ML models to analyze price trends for smarter entry/exit points.
2. **Sentiment Analysis:** Using NLP to process news headlines and adjust trading strategy in real-time.
3. **Advanced Risk Management:** Implementing autonomous Stop-Loss and Take-Profit protocols based on market volatility.

---