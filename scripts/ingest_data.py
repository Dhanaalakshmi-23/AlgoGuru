import os
import pinecone
from llama_index.core import SimpleDirectoryReader, VectorStoreIndex
from llama_index.core import StorageContext
from llama_index.vector_stores.pinecone import PineconeVectorStore
from llama_index.llms.huggingface import HuggingFaceLLM
from llama_index.embeddings.huggingface import HuggingFaceEmbedding
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")
PINECONE_ENVIRONMENT = os.getenv("PINECONE_ENVIRONMENT")
INDEX_NAME = "aiml-book-index"

# Initialize Pinecone
pc = pinecone.Pinecone(api_key=PINECONE_API_KEY)

# Define embedding model from Hugging Face
embed_model = HuggingFaceEmbedding(model_name="BAAI/bge-small-en-v1.5")

# --- Function to create and populate the index ---
def create_pinecone_index():
    print("Initializing Pinecone index...")
    
    # Check if index exists, and create if not
    if INDEX_NAME not in pc.list_indexes().names:
        pc.create_index(
            name=INDEX_NAME, 
            dimension=embed_model.get_query_embedding("hello").shape[0], 
            metric="cosine", 
            spec=pinecone.ServerlessSpec(cloud="aws", region=PINECONE_ENVIRONMENT)
        )
    
    pinecone_index = pc.Index(INDEX_NAME)
    return pinecone_index

# --- Main ingestion logic ---
if __name__ == "__main__":
    
    # Create or get the Pinecone index
    pinecone_index = create_pinecone_index()
    
    # Set up LlamaIndex Vector Store
    vector_store = PineconeVectorStore(
        pinecone_index=pinecone_index,
    )
    
    # Load documents from the data folder
    print("Loading documents...")
    documents = SimpleDirectoryReader("./data/").load_data()
    
    # Use LlamaIndex to create the vector store and index from documents
    print("Creating and populating LlamaIndex with embeddings...")
    storage_context = StorageContext.from_defaults(vector_store=vector_store)
    
    # This will chunk the documents and create embeddings, then upload to Pinecone
    index = VectorStoreIndex.from_documents(
        documents,
        storage_context=storage_context,
        embed_model=embed_model,
        show_progress=True,
    )
    
    print("Ingestion complete. Documents are now in your Pinecone index.")