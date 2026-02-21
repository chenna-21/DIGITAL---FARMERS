import sys
print(f"Python: {sys.version}")
try:
    import langchain
    print(f"LangChain version: {langchain.__version__}")
    print(f"LangChain path: {langchain.__path__}")
except Exception as e:
    print(f"Import langchain failed: {e}")

try:
    from langchain.chains import RetrievalQA
    print("Successfully imported RetrievalQA from langchain.chains")
except ImportError as e:
    print(f"Failed to import RetrievalQA from langchain.chains: {e}")

try:
    from langchain_community.chains import RetrievalQA
    print("Successfully imported RetrievalQA from langchain_community.chains")
except ImportError as e:
    print(f"Failed to import RetrievalQA from langchain_community.chains: {e}")
