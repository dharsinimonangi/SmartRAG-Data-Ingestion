
import argparse

from src.ingestion import run_ingestion
from src.chunking import STRATEGIES


def main():

    parser = argparse.ArgumentParser(
        description="RAG Data Ingestion Pipeline"
    )

    parser.add_argument(
        "--input",
        default="data",
        help="Input document folder"
    )

    parser.add_argument(
        "--strategy",
        choices=STRATEGIES.keys(),
        default="recursive"
    )

    parser.add_argument(
        "--size",
        type=int,
        default=500
    )

    parser.add_argument(
        "--overlap",
        type=int,
        default=50
    )

    parser.add_argument(
        "--output",
        default="output/chunks.jsonl"
    )

    args = parser.parse_args()

    run_ingestion(
        input_path=args.input,
        output_path=args.output,
        strategy=args.strategy,
        chunk_size=args.size,
        overlap=args.overlap
    )


if __name__ == "__main__":
    main()
