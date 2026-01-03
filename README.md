# LangChain + Groq Translator Application

## 📌 Project Overview

This project is  built using **LangChain Expression Language (LCEL)**, **Groq LLM**, **FastAPI**, **LangServe**, and **Streamlit**. The application exposes a LangChain runnable as a REST API and provides a simple Streamlit-based frontend to translate English text into **Nepali**.

This project demonstrates how modern LLM pipelines can be deployed as APIs and consumed by client applications, making it suitable for academic project and real-world experimentation.

---

## 🧩 Architecture

```
Streamlit (Client UI)
        |
        |  HTTP POST (/chain/invoke)
        v
FastAPI + LangServe (API Server)
        |
        v
LangChain (LCEL)
        |
        v
Groq LLM (compound-mini)
```

---

## 🚀 Features

* Uses **Groq LLM** via `langchain-groq`
* Built with **LangChain Expression Language (LCEL)**
* REST API powered by **FastAPI + LangServe**
* Simple **Streamlit UI** for user interaction
* Environment variables secured using `.env`
* Isolated Python environment using **virtual environment**

---

## 📁 Project Structure

```
project-root/
│
├── server.py          # FastAPI + LangServe backend
├── client.py          # Streamlit frontend
├── requirements.txt   # Project dependencies
├── .env               # Environment variables (API keys)
├── README.md          # Project documentation
└── venv/              # Virtual environment (not committed)
```

---

## 🔐 Environment Setup

### 1️⃣ Create & Activate Virtual Environment

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

---

### 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 3️⃣ Configure Environment Variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key_here
```

⚠️ **Do not commit `.env` file to GitHub**

---

## ▶️ Running the Application

### Step 1: Start the API Server

```bash
python server.py
```

Server will run at:

```
http://127.0.0.1:8000
```

Swagger Docs:

```
http://127.0.0.1:8000/docs
```

---

### Step 2: Run the Streamlit Client

```bash
streamlit run client.py
```

Streamlit app will open at:

```
http://localhost:8501
```

---

## 🧪 API Usage Example

**Endpoint:**

```
POST /chain/invoke
```

**Request Body:**

```json
{
  "input": {
    "language": "Nepali",
    "text": "Good morning"
  }
}
```

**Response:**

```json
{
  "output": "शुभ प्रभात"
}
```

---

## 🛠 Technologies Used

* Python 3.x
* LangChain
* LangServe
* Groq LLM
* FastAPI
* Streamlit
* Uvicorn
* Requests
* python-dotenv

---

## 🎓 Academic Relevance

This project is ideal for:

* Understanding **LLM APIs & deployment**
* Learning **LCEL & LangServe**
* Demonstrating **Use of streamlit for UI**

---

## ⚠️ Notes

* Ensure the API server is running before starting Streamlit
* API key must be valid and active
* Virtual environment is strongly recommended

---

## 📜 License

This project is for **educational purposes**.

---

## 🙌 Acknowledgements

* LangChain
* Groq
* FastAPI
* Streamlit
