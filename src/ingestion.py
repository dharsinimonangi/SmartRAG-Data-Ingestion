
import json
from pathlib import Path

from src.loaders import load_documents
from src.chunking import STRATEGIES


def run_ingestion(
    input_path="data",
    output_path="output/chunks.jsonl",
    strategy="recursive",
    chunk_size=500,
    overlap=50
):

    # Check selected strategy
    if strategy not in STRATEGIES:
        raise ValueError("Invalid chunking strategy")

    # Load documents
    documents = load_documents(input_path)

    # Create output folder
    output = Path(output_path)
    output.parent.mkdir(parents=True, exist_ok=True)

    chunker = STRATEGIES[strategy]

    total_chunks = 0

    # Open JSONL output file
    with open(output, "w", encoding="utf-8") as file:

        for document in documents:

            text = document["text"]

            # Apply selected chunking strategy
            chunks = chunker(text, chunk_size, overlap)

            for index, chunk in enumerate(chunks):

                # Generate metadata
                chunk_data = {
                    "chunk_id": index + 1,
                    "source": document["source"],
                    "file_type": document["file_type"],
                    "strategy": strategy,
                    "chunk_size": len(chunk),
                    "text": chunk
                }

                # Save each chunk as JSON
                file.write(
                    json.dumps(chunk_data, ensure_ascii=False) + "\n"
                )

                total_chunks += 1

    print("\n========== INGESTION REPORT ==========")
    print("Documents loaded:", len(documents))
    print("Strategy used:", strategy)
    print("Total chunks generated:", total_chunks)
    print("Output file:", output)
    print("======================================")

    return total_chunks


if __name__ == "__main__":

    run_ingestion()
