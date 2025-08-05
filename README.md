# AlgoGuru

**“Want to brush up AIML? Don’t panic—just ask.”**

**AlgoGuru** is your personal AI-powered chatbot designed to help you **revise Artificial Intelligence and Machine Learning topics**—right when you need it most. Whether you're cramming hours before an interview or brushing up on your fundamentals, this bot understands your pressure and delivers crisp, focused answers that matter.

---

## 💡 About The Project

We know what it's like: your interview is in a few hours, your notes are scattered, and you’re scrolling through PDFs and slides, trying to remember the difference between a CNN and an RNN.  
**AlgoGuru** is built to ease that chaos.

This chatbot **acts like a digital study partner**, trained on curated AIML resources, available 24/7 to answer your last-minute doubts in a calm, clear, and supportive tone. It doesn’t just throw definitions at you—it *guides you through them*.

---

## ✨ Key Features

- 🧠 **Context-aware responses** to technical AIML interview questions.
- 🔍 **Retrieval-Augmented Generation (RAG)** pipeline for accurate, source-backed answers.
- 📚 **Smart revision support** using actual textbook and reference material.
- ⏱️ **Lightning-fast performance**—answers within seconds.
- 💬 **Conversational interface** with a focus on empathy and clarity.
- 🎯 **Built for urgency**—optimized for last-minute cramming and quick clarifications.

---

## ⚙️ Technology Stack

| Layer                | Tool/Library             |
|---------------------|--------------------------|
| **Frontend**         | Streamlit                |
| **Data Processing**  | LlamaIndex               |
| **Vector Database**  | Pinecone                 |
| **LLM/Embeddings**   | Hugging Face models      |
| **Backend Logic**    | Python                   |

---

## 🔁 How It Works

At the heart of **AlgoGuru** is a **Retrieval-Augmented Generation (RAG)** pipeline designed to combine fast recall with intelligent response generation:

1. 📥 **Data Ingestion**  
   AIML study material (PDFs, notes, etc.) is broken down and embedded using **LlamaIndex**. This ensures meaningful chunks for downstream retrieval.

2. 🧠 **Embedding & Storage**  
   Each chunk is transformed into vector form using **Hugging Face embeddings** and stored in **Pinecone**, a high-performance vector database.

3. 🔍 **Retrieval Phase**  
   When a user asks a question, the chatbot searches Pinecone for the most relevant content using semantic similarity.

4. 🗣️ **Answer Generation**  
   The retrieved context is then passed to a **Hugging Face LLM**, which crafts a clear, human-like response tailored to the question and the content it pulled.


**AlgoGuru** – When the clock is ticking, and clarity counts.
