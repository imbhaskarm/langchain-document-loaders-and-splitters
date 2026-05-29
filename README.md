# LangChain Document Loaders and Text Splitters

Standalone Python scripts covering every major LangChain document loader and text splitter. Each script is self-contained and runnable from the terminal with no extra setup beyond installing dependencies.

Built while learning how LangChain ingests data from different sources before it reaches a vector store.

---

## Project Structure

```
langchain-document-loaders-and-splitters/
├── loaders/
│   ├── load_text.py         # TextLoader — plain .txt file
│   ├── load_pdf.py          # PyPDFLoader — page-by-page PDF loading
│   ├── load_web.py          # WebBaseLoader + BeautifulSoup filtering
│   ├── load_arxiv.py        # ArxivLoader — load papers by ID
│   ├── load_wikipedia.py    # WikipediaLoader — load articles by query
│   └── data/
│       └── speech.txt         # Sample text file (Gettysburg Address)
├── splitters/
│   ├── character_splitter.py    # CharacterTextSplitter on speech.txt
│   └── recursive_splitter.py    # RecursiveCharacterTextSplitter on a PDF
├── requirements.txt
└── .gitignore
```

> **Note on PDF files:** Large PDFs are excluded from this repo via `.gitignore`.
> For `load_pdf.py` and `recursive_splitter.py`, download any PDF and save it as `loaders/data/attention.pdf`.
> The original used the "Attention Is All You Need" paper (available free on Arxiv: https://arxiv.org/abs/1706.03762).

---

## Setup

```bash
git clone https://github.com/imbhaskarm/langchain-document-loaders-and-splitters.git
cd langchain-document-loaders-and-splitters
python -m venv .venv

# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate

pip install -r requirements.txt
```

No API key needed for most scripts. The web, Arxiv, and Wikipedia loaders make live HTTP requests.

---

## Run

**Loaders:**
```bash
python loaders/load_text.py
python loaders/load_web.py
python loaders/load_arxiv.py
python loaders/load_wikipedia.py

# Requires a PDF at loaders/data/attention.pdf
python loaders/load_pdf.py
```

**Splitters:**
```bash
python splitters/character_splitter.py

# Requires a PDF at loaders/data/attention.pdf
python splitters/recursive_splitter.py
```

---

## Loader Quick Reference

| Script | Source | Key Class |
|---|---|---|
| `load_text.py` | Local `.txt` file | `TextLoader` |
| `load_pdf.py` | Local `.pdf` file | `PyPDFLoader` |
| `load_web.py` | Live URL + HTML filtering | `WebBaseLoader` |
| `load_arxiv.py` | Arxiv paper ID | `ArxivLoader` |
| `load_wikipedia.py` | Wikipedia search query | `WikipediaLoader` |

---

## What I Learned

- All LangChain loaders return a list of `Document` objects with `.page_content` and `.metadata` — the interface is consistent regardless of source
- `WebBaseLoader` with `bs_kwargs` and `SoupStrainer` is the right way to filter specific HTML sections; loading the full page and slicing strings is fragile
- `RecursiveCharacterTextSplitter` tries `["\n\n", "\n", " ", ""]` in order until chunks fit the size limit — `CharacterTextSplitter` only uses one separator
- Chunk overlap matters: too little and you lose context at boundaries; too much and you waste embedding budget

---

## GitHub Topics

`langchain` `rag` `document-loaders` `text-splitting` `python`
