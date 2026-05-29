"""Load a plain text file using LangChain TextLoader."""
from langchain_community.document_loaders import TextLoader

loader = TextLoader("data/speech.txt")
docs = loader.load()

print(f"Loaded {len(docs)} document(s)")
print(docs[0].page_content[:300])
