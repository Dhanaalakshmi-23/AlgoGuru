import os
import streamlit as st
import pinecone
from llama_index.core import VectorStoreIndex
from llama_index.vector_stores.pinecone import PineconeVectorStore
from llama_index.llms.huggingface import HuggingFaceLLM
from llama_index.embeddings.huggingface import HuggingFaceEmbedding
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# --- Configuration ---
PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")
PINECONE_ENVIRONMENT = os.getenv("PINECONE_ENVIRONMENT")
INDEX_NAME = "aiml-book-index"

# --- Initialization functions ---

@st.cache_resource(show_spinner=False)
def get_index():
    with st.spinner(
        "Loading AIML knowledge base... This might take a moment!"
    ):
        # Initialize Pinecone and get the index
        pc = pinecone.Pinecone(api_key=PINECONE_API_KEY)
        pinecone_index = pc.Index(INDEX_NAME)
        
        # Define embedding model from Hugging Face
        embed_model = HuggingFaceEmbedding(model_name="BAAI/bge-small-en-v1.5")
        
        # Connect LlamaIndex to the Pinecone vector store
        vector_store = PineconeVectorStore(pinecone_index=pinecone_index)
        
        # Create an index instance from the existing vector store
        index = VectorStoreIndex.from_vector_store(
            vector_store,
            embed_model=embed_model,
        )
        return index

@st.cache_resource
def get_llm():
    # Define LLM from Hugging Face
    # Using a small, lightweight model for demonstration.
    # You can change this to a different model.
    llm = HuggingFaceLLM(
        model_name="HuggingFaceH4/zephyr-7b-alpha",
        tokenizer_name="HuggingFaceH4/zephyr-7b-alpha",
        max_new_tokens=256,
    )
    return llm

# --- Main Streamlit app UI and logic ---

st.set_page_config(
    page_title="AIML Book Chatbot",
    page_icon="📚",
    layout="centered",
    initial_sidebar_state="auto",
)

st.title("📚 AIML Book Chatbot")
st.info(
    "Ask me anything about the AIML book! I will retrieve information directly from the PDF.",
    icon="💡"
)

# Get the index and LLM
index = get_index()
llm = get_llm()

# Set up the chat engine
chat_engine = index.as_chat_engine(chat_mode="condense_plus_context", verbose=True, llm=llm)

# Initialize chat history in session state
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat messages from history on app rerun
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Accept user input
if prompt := st.chat_input("What is AIML?"):
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})
    # Display user message in chat message container
    with st.chat_message("user"):
        st.markdown(prompt)

    # Display assistant response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = chat_engine.chat(prompt)
            st.markdown(response.response)
    
    # Add assistant response to chat history
    st.session_state.messages.append({"role": "assistant", "content": response.response})