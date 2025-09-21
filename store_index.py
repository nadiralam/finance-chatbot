import os
from dotenv import load_dotenv
from pinecone import Pinecone
from langchain_pinecone import PineconeVectorStore

from src.helper import load_pdf_files, filter_to_minimal_docs, text_split
from langchain_google_genai import GoogleGenerativeAIEmbeddings   
from pinecone import ServerlessSpec

load_dotenv()

# Setting the environment variable
PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")   

os.environ["PINECONE_API_KEY"] = PINECONE_API_KEY
os.environ["GOOGLE_API_KEY"] = GEMINI_API_KEY   

pinecone_api_key = PINECONE_API_KEY
pc = Pinecone(api_key=pinecone_api_key)


index_name = "langchainvector"

if not pc.has_index(index_name):
    pc.create_index(
        name=index_name,
        dimension=768, 
        metric="cosine",
        spec=ServerlessSpec(
            cloud="aws",  
            region="us-east-1"
        )
    )

embeddings = GoogleGenerativeAIEmbeddings(model="models/embedding-001")

extracted_data = load_pdf_files("data")
filtered_docs = filter_to_minimal_docs(extracted_data)
text_chunks = text_split(filtered_docs)

docsearch = PineconeVectorStore.from_documents(
    documents=text_chunks,
    embedding=embeddings,
    index_name=index_name
)
