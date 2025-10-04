# 🚀 FastAPI WebSocket Download Project

This project demonstrates how to build a **WebSocket API** with **FastAPI** to track file download progress in real-time.  
The client sends a file URL and desired filename, and the server streams back the **download progress percentage**.

---

## 🧠 Features

- **FastAPI WebSocket** endpoint for real-time communication  
- Track and stream file download progress  
- Simple client-server architecture  
- Async I/O with `asyncio` for efficient downloads  

---

## 📁 Project Structure

```
First/
│
├── main.py               # Main FastAPI application with WebSocket
├── pyproject.toml        # Project dependencies and configuration
├── uv.lock               # Uv dependency lock file
├── README.md             # Project documentation
└── .venv/                # Virtual environment (ignored)
```

---

## 🧩 Requirements

- **Python 3.10+**
- **FastAPI**
- **Uvicorn**
- **Requests**
- **Asyncio**

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the repository
```bash
git clone http://github.com/Tahir-Abbas-555/fastapi-websocket-downloader
cd fastapi-websocket-download
```

### 2️⃣ Create and activate a virtual environment
```bash
uv venv
source .venv/bin/activate   # On Linux/Mac
.venv\Scripts\activate      # On Windows
```

### 3️⃣ Install dependencies using [uv](https://github.com/astral-sh/uv)
```bash
uv pip install -r pyproject.toml
```
or if using pip:
```bash
pip install fastapi uvicorn[standard] requests
```

---

## ▶️ Run the Server

Use **Uvicorn** to start the FastAPI app:

```bash
uvicorn main:app --reload
```

The server will run at:
```
ws://127.0.0.1:8000/ws/download
```

---

## 🌐 WebSocket API

### **WebSocket: `/ws/download`**

**1. Client sends a JSON message** with download details:
```json
{
  "url": "https://example.com/file.zip",
  "filename": "myfile.zip"
}
```

**2. Server responds with progress updates** (as JSON messages):
```json
{"progress": 10}
{"progress": 35}
{"progress": 70}
{"progress": 100}
```

**3. Once complete:**
```json
{"status": "Download complete", "file": "myfile.zip"}
```

---

## 🧰 Tools Used

- [FastAPI](https://fastapi.tiangolo.com/)
- [Requests](https://docs.python-requests.org/)
- [Uvicorn](https://www.uvicorn.org/)
- [Asyncio](https://docs.python.org/3/library/asyncio.html)

---

## 💡 Author

**Tahir Abbas Shaikh**  
Machine Learning & Backend Engineer  
📧 [tahirabbasshaikh555@gmail.com](mailto:tahirabbasshaikh555@gmail.com)  
🌐 [GitHub](https://github.com/Tahir-Abbas-555)

---

## 📜 License

This project is licensed under the **MIT License** – feel free to use and modify it.
