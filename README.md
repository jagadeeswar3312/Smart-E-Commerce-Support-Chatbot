🛒 Smart E-Commerce Support Chatbot

A role-based e-commerce chatbot that answers user questions about orders, products, returns, and refunds using a structured database and policy documents. The project is designed with a clean backend architecture and is ready for AI + RAG integration.

📌 Project Overview

This project simulates an Amazon-style customer support chatbot.
It allows customers and managers to ask natural language questions and get accurate answers based on real data stored in a SQL database.

The current version is a static backend implementation, built to ensure correctness and reliability before adding AI features.

🧠 Key Features

Role-based access (Customer / Manager)

Order history and order status queries

Return and refund status handling

Product and payment-related queries

SQLite database as the single source of truth

Policy documents prepared for RAG-based explanations

Modular and scalable architecture

🗂️ Project Structure
ecomers-bot/
│
├── main.py
│
├── Backend/
│   ├── chatbot_app.py
│   ├── intent_router.py
│   ├── explanation_layer.py
│   └── __init__.py
│
├── database/
│   ├── init_db.py
│   ├── seed_data.py
│   ├── queries.py
│   ├── ecommerce.db
│   └── __init__.py
│
└── documents/
    ├── refund_policy.txt
    ├── return_policy.txt
    ├── order_policy.txt
    ├── delivery_policy.txt
    └── payment_policy.txt

⚙️ Tech Stack

Language: Python

Database: SQLite

Interface: Command Line (CLI)

AI (Planned): OpenAI API + RAG

UI (Planned): Gradio

▶️ How to Run
1️⃣ Clone the repository
git clone <your-repo-url>
cd ecomers-bot

2️⃣ Create database and tables
python database/init_db.py

3️⃣ Insert sample data
python database/seed_data.py

4️⃣ Run the chatbot
python main.py

🧪 Sample Usage

Customer

Role: customer
User ID: 2
Question: Did I get my refund amount?


Manager

Role: manager
Question: Show pending orders

📚 Policy Documents

The documents/ folder contains business rules such as:

Return eligibility

Refund timelines

Delivery conditions

These are prepared for Retrieval-Augmented Generation (RAG) and will be used by AI to generate grounded explanations.

🚀 Future Enhancements

Replace rule-based intent detection with LLM inference

Integrate RAG using policy documents

Add OpenAI API for AI-generated responses

Build a web interface using Gradio or FastAPI

Add authentication and logging

📌 Author

Developed as a learning-focused backend + AI-ready project to demonstrate system design, database integration, and RAG concepts.
