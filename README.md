Samsung Sales Chatbot

Cozy and Comfortable Conversational Interface for Samsung Customers

Overview

The Samsung Sales Chatbot is a friendly AI-powered assistant designed to help customers interact with Samsung products and services efficiently. The chatbot provides real-time responses to user queries through a sleek, cozy interface.

This project uses:

FastAPI – Backend API for handling chat requests.

OpenAI API – AI responses generated via the OpenAI language model.

HTML/CSS – Frontend interface with a warm, cozy design theme.

Features

Real-time chat responses for customer inquiries.

Inviting, user-friendly interface with a cozy design.

Samsung branding with logo integrated into the interface.

Supports OpenAI API key integration for AI-powered responses.

Setup & Installation

Clone the repository (or download the project files).

Install dependencies:

pip install -r requirements.txt


Set your OpenAI API key:

export OPENAI_API_KEY="your_api_key_here"  # Linux / Mac
setx OPENAI_API_KEY "your_api_key_here"     # Windows PowerShell


Run the backend server:

uvicorn main:app --reload


Open index.html in your browser to interact with the chatbot.

Usage

Type your questions or requests into the input box.

The chatbot will respond in real-time with helpful information.

Enjoy a cozy, comfortable user experience that aligns with Samsung's branding.

Notes

Make sure your OpenAI API key has sufficient quota to avoid 429 - insufficient_quota errors.

The design is fully responsive and can be customized via the inline CSS in index.html.

License

This project is open-source and free to use for personal or educational purposes.