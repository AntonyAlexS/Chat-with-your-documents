📄 Chat with Your Documents (Ollama)

A document chatbot that allows users to upload PDF or TXT files and have continuous, multi-turn conversations about the document using a local Ollama LLM.
The chat continues naturally until the user types exit, which resets the session and allows uploading a new document.

🚀 Features

📁 Upload PDF or TXT documents

🧠 Context-aware answers based only on the uploaded document

🔁 Ask unlimited follow-up questions

🚪 Type exit to reset chat and upload a new document

🔒 File upload size restricted to 200 MB

⚡ Runs 100% locally using Ollama

🖥️ Simple and clean Streamlit UI

🛠️ Tech Stack

Python

Streamlit – Web UI

Ollama – Local LLM inference

PyPDF – PDF text extraction



📦 Requirements

Python 3.9+

Ollama installed on your system

Install Ollama

👉 https://ollama.com/download



🧠 How It Works

Upload a PDF or TXT file (≤ 200 MB)

The document is loaded into session memory

Ask questions naturally, like ChatGPT

The assistant answers only using document content

Type "exit" to:

Clear conversation
Clear document
Upload a new file

