🤖 AI-Powered Order Tracking Agent

An intelligent customer support agent built with Python and Streamlit that helps users track their orders, view complete order details, estimate delivery dates, predict possible delays, and discover cheaper product alternatives.

The agent uses intent recognition to understand different ways customers ask the same question and maintains conversation memory, allowing follow-up questions without requiring the order ID again.

⸻

✨ Features

* 📦 Order Tracking
* 📋 Complete Order Details
* 📅 Delivery ETA
* ⚠️ Delay Prediction
* 🧠 Intent Recognition
* 💬 Conversation Memory
* 💰 Cheaper Product Alternatives
* 🧪 Unit Testing using Pytest
* 🎨 Interactive Streamlit Chat Interface

⸻

🛠️ Tech Stack

Technology	Purpose
Python	Backend Logic
Streamlit	User Interface
Pytest	Unit Testing

⸻

📂 Project Structure

agentic-ai/
├── app.py
├── agent.py
├── data.py
├── tools.py
├── test_agent.py
├── requirements.txt
└── README.md

⸻

⚙️ Installation

Clone the repository

git clone <repository-url>

Move into the project directory

    cd agentic-ai

Install the required packages

    python3 -m pip install -r requirements.txt

Run the application

    python3 -m streamlit run app.py

⸻

🚀 How to Use

Launch the Streamlit application and ask questions in natural language.

Example Queries

Track ORD-1002
Where is my order ORD-1002?
Show details of ORD-1002
Tell me everything about ORD-1002
Show its details
When will it arrive?
ETA?
Any cheaper alternative?

The AI agent understands different ways of asking the same question and automatically remembers the last order discussed during the conversation.

⸻

🧪 Testing

Run all unit tests using:

pytest

Expected Output

=======================================================
test_agent.py ......                           [100%]
6 passed in 0.01s
=======================================================

⸻


🔮 Future Improvements

* 🤖 LLM-based Intent Detection (Gemini/OpenAI)
* 🗄️ Real Database Integration
* 🚚 Live Shipment Tracking APIs
* 📧 Email & SMS Notifications
* 🎤 Voice Assistant Support
* 🔐 User Authentication and Authorization
* 📊 Admin Dashboard
* 📈 Order Analytics
* 🌍 Multi-language Support
* 📱 Mobile Application Integration

⸻

👨‍💻 Author

Rounak Soni

MCA (AI) Student
Roll no : T25CJIMC618
section: z1

Python | AI | Machine Learning | Full Stack Development

⸻

📄 License

This project is intended for educational and learning purposes.