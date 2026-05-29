"""Load a paper from Arxiv by its paper ID."""
from langchain_community.document_loaders import ArxivLoader

# 1706.03762 is 'Attention Is All You Need'
loader = ArxivLoader(query="1706.03762", load_max_docs=1)
docs = loader.load()

print(f"Loaded {len(docs)} paper(s)")
print(docs[0].page_content[:500])
