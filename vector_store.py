import os
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import CharacterTextSplitter
from langchain_community.embeddings import SentenceTransformerEmbeddings
from langchain_community.vectorstores import Chroma

# --- UPDATE THIS LINE ---
DOCUMENTS_DIR = "docs" 
VECTOR_DB_DIR = "database/chroma_db"

def initialize_vector_store():
    print(f"🔍 Looking in folder: '{DOCUMENTS_DIR}'")
    
    if not os.path.exists(DOCUMENTS_DIR):
        print(f"❌ Error: The folder '{DOCUMENTS_DIR}' does not exist. Please check the name.")
        return

    all_documents = []
    
    # Load all .txt files from the 'docs' folder
    files = [f for f in os.listdir(DOCUMENTS_DIR) if f.endswith(".txt")]
    
    if not files:
        print(f"⚠️ No .txt files found in '{DOCUMENTS_DIR}'.")
        return

    print(f"📄 Found: {files}")

    for filename in files:
        loader = TextLoader(os.path.join(DOCUMENTS_DIR, filename), encoding='utf-8')
        all_documents.extend(loader.load())

    # Split text into chunks
    text_splitter = CharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    docs = text_splitter.split_documents(all_documents)

    # Create Embeddings
    print("🧠 Generating embeddings... this may take a minute.")
    embedding_function = SentenceTransformerEmbeddings(model_name="all-MiniLM-L6-v2")

    # Save to ChromaDB
    vectorstore = Chroma.from_documents(
        documents=docs, 
        embedding=embedding_function,
        persist_directory=VECTOR_DB_DIR
    )
    
    print(f"✨ SUCCESS: Vector store created with {len(docs)} chunks from your docs folder.")
    return vectorstore

def query_policy(question):
    embedding_function = SentenceTransformerEmbeddings(model_name="all-MiniLM-L6-v2")
    db = Chroma(persist_directory=VECTOR_DB_DIR, embedding_function=embedding_function)
    docs = db.similarity_search(question, k=2)
    return "\n".join([doc.page_content for doc in docs])

if __name__ == "__main__":
    initialize_vector_store()