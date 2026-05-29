"""Load a PDF file page by page using PyPDFLoader."""
from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader("data/attention.pdf")
docs = loader.load()

print(f"Total pages loaded: {len(docs)}")
print(f"First page preview:\n{docs[0].page_content[:400]}")
print(f"Metadata: {docs[0].metadata}")
