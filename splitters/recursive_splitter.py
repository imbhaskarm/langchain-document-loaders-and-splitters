"""Split a PDF using RecursiveCharacterTextSplitter."""
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

loader = PyPDFLoader("../loaders/data/attention.pdf")
docs = loader.load()

splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200
)

# Limit to first 10 pages for speed
chunks = splitter.split_documents(docs[:10])
print(f"Pages loaded: {len(docs[:10])}")
print(f"Total chunks: {len(chunks)}")
print(f"\nFirst chunk preview:\n{chunks[0].page_content[:400]}")
