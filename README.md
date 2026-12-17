
# SmartRAG - RAG Data Ingestion Pipeline

## 1. Project Overview

SmartRAG is a Python-based document ingestion pipeline designed for Retrieval-Augmented Generation (RAG) systems.

It loads documents, extracts text, divides content into smaller chunks using different chunking strategies, generates metadata and stores the results in JSONL format.

## 2. Features

- PDF document loading
- TXT document loading
- Markdown document loading
- Multiple document ingestion
- Fixed-size chunking
- Recursive chunking
- Token-based chunking
- Markdown-based chunking
- Chunk metadata generation
- JSONL output storage
- Command-line interface
- Chunking strategy comparison

## 3. Technologies Used

- Python 3.14
- PyPDF
- JSON
- Regular Expressions
- VS Code

## 4. Chunking Strategies

### Fixed-size Chunking
Divides text into fixed character-sized chunks with overlap.

### Recursive Chunking
Splits text using paragraph, line, sentence and word boundaries.

### Token-based Chunking
Divides text into estimated token-sized groups.

### Markdown-based Chunking
Splits Markdown documents according to headings and sections.

## 5. Project Structure

```text
SmartRAG/
├── data/
│   ├── cloud/
│   │   └── cloud_basics.md
│   └── devops/
│       └── git_github.md
├── output/
├── src/
│   ├── __init__.py
│   ├── loaders.py
│   ├── chunking.py
│   └── ingestion.py
├── rag_cli.py
├── demo_chunking.py
├── requirements.txt
└── README.md
```

## 6. Installation

Install dependencies:

```bash
pip install -r requirements.txt
```

## 7. Execution

Run the ingestion pipeline:

```bash
python -m src.ingestion
```

Run using the command-line interface:

```bash
python rag_cli.py --strategy fixed
```

Compare all chunking strategies:

```bash
python demo_chunking.py
```

## 8. Output

Generated JSONL files are stored in the output directory.

Each chunk contains:
- Chunk ID
- Source document
- File type
- Chunking strategy
- Chunk size
- Extracted text

## 9. Testing Results

Successfully tested with multiple Markdown documents.

All four chunking strategies generated output successfully.

## 10. Conclusion

SmartRAG demonstrates the document ingestion stage of a RAG pipeline through document loading, text extraction, multiple chunking strategies and structured metadata generation.
