
from src.ingestion import run_ingestion

strategies = ["fixed", "recursive", "token", "markdown"]

print("\nRAG CHUNKING STRATEGY COMPARISON")
print("================================")

for strategy in strategies:

    print("\nTesting:", strategy)

    run_ingestion(
        input_path="data",
        output_path=f"output/{strategy}_chunks.jsonl",
        strategy=strategy,
        chunk_size=500,
        overlap=50
    )

print("\nAll strategies completed successfully!")
