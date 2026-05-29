"""Load Wikipedia articles by search query."""
from langchain_community.document_loaders import WikipediaLoader

loader = WikipediaLoader(query="Generative AI", load_max_docs=2)
docs = loader.load()

print(f"Loaded {len(docs)} article(s)")
print(f"Metadata: {docs[0].metadata}")
print(docs[0].page_content[:300])
