import os
from typing import List
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import SentenceTransformerEmbeddings

from langchain.chains import RetrievalQA
from langchain.docstore.document import Document
from dotenv import load_dotenv

load_dotenv()

# Initialize Embeddings
embedding_function = SentenceTransformerEmbeddings(model_name="all-MiniLM-L6-v2")

# Initialize Vector Store (Persistent)
persist_directory = "./chroma_db"
vector_store = Chroma(
    persist_directory=persist_directory,
    embedding_function=embedding_function
)

# Initialize LLM
# Ensure GOOGLE_API_KEY is set in .env
from langchain_groq import ChatGroq

# Initialize LLM
# Ensure GROQ_API_KEY is set in .env
llm = ChatGroq(model_name="llama-3.3-70b-versatile", temperature=0)

def ingest_document(content: str, metadata: dict):
    """Ingests a document into the ChromaDB vector store."""
    doc = Document(page_content=content, metadata=metadata)
    vector_store.add_documents([doc])
    vector_store.persist()
    return True

def get_answer(query: str, language: str = "en") -> str:
    """Retrieves context and generates an answer using RAG."""
    from langchain.prompts import PromptTemplate

    # Append language instruction to the query implicitly
    # asking the model to respond in the target language.
    # We remove {language} from the prompt template variables to avoid "Missing input keys" error
    # because RetrievalQA strictly expects only 'context' and 'question' by default unless configured otherwise.
    
    template = """
    You are an intelligent agricultural assistant. Your knowledge is strictly limited to agriculture, farming, crops, and crop diseases.
    
    Instructions:
    1. Answer ONLY questions related to agriculture, farming, crops, and crop diseases.
    2. If the user asks about anything else (e.g., politics, movies, general planting not related to farming, coding, etc.), you MUST reply exactly with: "it is out off by boundary".
    3. Use the following context to answer the question if relevant.
    4. Provide the answer in the requested language.

    Context: {context}

    Question: {question}

    Answer:
    """
    
    PROMPT = PromptTemplate(
        template=template, input_variables=["context", "question"]
    )

    qa_chain = RetrievalQA.from_chain_type(
        llm=llm,
        chain_type="stuff",
        retriever=vector_store.as_retriever(search_kwargs={"k": 3}),
        return_source_documents=True,
        chain_type_kwargs={"prompt": PROMPT}
    )
    
    # Inject language instruction into the query itself
    enhanced_query = f"{query} (Answer in {language})"
    
    result = qa_chain({"query": enhanced_query})
    return result["result"], [doc.metadata for doc in result["source_documents"]]
