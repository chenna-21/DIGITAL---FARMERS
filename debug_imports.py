
try:
    import langchain
    print(f"LangChain version: {langchain.__version__}")
    print(f"LangChain path: {langchain.__file__}")
except ImportError as e:
    print(f"Error importing langchain: {e}")

try:
    from langchain.chains import RetrievalQA
    print("Successfully imported RetrievalQA from langchain.chains")
except ImportError as e:
    print(f"Error importing RetrievalQA from langchain.chains: {e}")

try:
    from langchain_community.chains import RetrievalQA
    print("Successfully imported RetrievalQA from langchain_community.chains")
except ImportError as e:
    print(f"Error importing RetrievalQA from langchain_community.chains: {e}")
