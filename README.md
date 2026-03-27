# 📘 RAG PDF Chatbot

This project is a **Retrieval-Augmented Generation (RAG) chatbot** built with [LangChain](https://www.langchain.com/), [OpenAI](https://platform.openai.com/), [Chroma](https://www.trychroma.com/), and [Gradio](https://www.gradio.app/).


## 📦 Installation

1. **Clone the repository**

```bash
git clone https://github.com/ahmadnasikinbinmashadi/ai-rag-pdf-chatbot.git
cd ai-rag-pdf-chatbot
```

2. **Set Up Environment Variables**

```bash
export OPENAI_API_KEY="your-api-key"    # macOS/Linux
setx OPENAI_API_KEY "your-api-key"      # Windows PowerShell
```

3. **Set Up Docker environment**

```bash
dokcer compose build
```

## ▶️ Usage
1. Place your PDF files in the data/ directory.

2. Run the app:
```bash
docker compose up -d
```

3. Open the local Gradio link in your browser (default: http://127.0.0.1:7860).

4. Start asking questions about the PDFs.