"""Command-line entry point."""
import argparse
from pathlib import Path
from .io_utils import load_dataset, format_result
from .planner import plan_delivery
from .benchmark import run_benchmarks


def main():
    root = Path(__file__).resolve().parent.parent
    parser = argparse.ArgumentParser(description="Mini-Courier Planner")
    parser.add_argument("--data", default=str(root / "data" / "sample_dataset.json"),
                        help="Path to a JSON dataset")
    parser.add_argument("--benchmark", action="store_true",
                        help="Run runtime experiments and create charts")
    parser.add_argument("--output", default=str(root / "results"),
                        help="Directory for generated results")
    args = parser.parse_args()

    if args.benchmark:
        csv_path = run_benchmarks(args.output)
        print(f"Benchmark complete. Results: {csv_path}")
        return

    data = load_dataset(args.data)
    result = plan_delivery(data)
    output = format_result(result)
    print(output)
    Path(args.output).mkdir(parents=True, exist_ok=True)
    (Path(args.output) / "sample_run_output.txt").write_text(output + "\n", encoding="utf-8")
    print(f"\nSaved output to {Path(args.output) / 'sample_run_output.txt'}")


if __name__ == "__main__":
    main()
