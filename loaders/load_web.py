"""Load and filter a webpage using WebBaseLoader + BeautifulSoup."""
import bs4
from langchain_community.document_loaders import WebBaseLoader

loader = WebBaseLoader(
    web_paths=["https://lilianweng.github.io/posts/2023-06-23-agent/"],
    bs_kwargs={
        "parse_only": bs4.SoupStrainer(
            class_=("post-title", "post-content", "post-header")
        )
    }
)

docs = loader.load()
print(f"Loaded {len(docs)} document(s)")
print(docs[0].page_content[:500])
