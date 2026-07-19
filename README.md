# 🧠 AskYourDoc - AI Database Chatbot

An AI-powered chatbot that allows users to chat with a SQLite database using natural language. Built with LangChain, Streamlit, and an LLM, the application converts user queries into SQL, retrieves data from the database, and returns easy-to-understand answers.

---

## 🚀 Features

- 💬 Chat with your SQLite database in natural language
- 🤖 AI-powered SQL query generation using LangChain
- 📊 Retrieves and explains database information
- 🖥️ Simple and interactive Streamlit interface
- ⚡ Fast response with LLM integration
- 🔒 Secure API key management using .env

---

## 🛠️ Tech Stack

- Python
- LangChain
- Streamlit
- SQLite
- Python Dotenv
- LLM (Gemini/OpenAI/Groq depending on your configuration)

---

## 📂 Project Structure

AskYourDoc/
│
├── app.py                 # Streamlit UI
├── agent.py               # AI Agent logic
├── db.py                  # Database connection
├── tools.py               # LangChain tools
├── cli.py                 # Command line interface
├── build_sample_db.py     # Creates sample database
├── store.db               # SQLite database
├── requirements.txt       # Dependencies
├── .env                   # API Keys
└── venv/                  # Virtual Environment (Not uploaded)
---

## ⚙️ Installation

### Clone the repository

### Create Virtual Environment

python -m venv venv
### Activate Virtual Environment

Windows

venv\Scripts\activate
Linux/Mac

source venv/bin/activate
### Install Dependencies

pip install -r requirements.txt
---

## 🔑 Environment Variables

Create a .env file and add your API key.

Example:

GOOGLE_API_KEY=your_api_key
or

OPENAI_API_KEY=your_api_key
(Use whichever provider your project is configured for.)

---

## ▶️ Run the Application

streamlit run app.py
The application will open in your browser.

---

## 💡 Example Questions

- Show all customers.
- How many products are available?
- List employees from the Sales department.
- What is the highest salary?
- Display the top 5 records.

---

## 📸 Demo

### Home Page
![Home](assets/home.png)

### Chat Interface
![Chat](assets/demo.png)

---

## 📌 Future Improvements

- Support multiple databases
- Chat history
- PDF & CSV data ingestion
- User authentication
- Query visualization
- Export chat history

---

## 👨‍💻 Author

Himanshu Mishra

- LinkedIn: https://www.linkedin.com/in/himanshu-mishra-1a58a7325
- GitHub: https://github.com/anxu1-crypto

---

## ⭐ If you found this project useful, don't forget to star the repository!