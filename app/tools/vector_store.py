from langchain_chroma import Chroma
from langchain_openai import OpenAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
import os

def create_local_rag_index(text_content: str, collection_name: str):
    """
    Chunks text and stores it in a local ChromaDB collection.
    """
    # Initialize embeddings INSIDE the function (Lazy Loading)
    embeddings = OpenAIEmbeddings(model="text-embedding-3-small")

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000, 
        chunk_overlap=100
    )
    chunks = text_splitter.split_text(text_content)

    persist_directory = f"./data/chroma_db/{collection_name}"
    
    vectorstore = Chroma.from_texts(
        texts=chunks,
        embedding=embeddings,
        persist_directory=persist_directory
    )
    
    return vectorstore.as_retriever(search_kwargs={"k": 3})