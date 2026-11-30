import json
import time
import argparse
from pathlib import Path

from backend.workflow.graph import verify_claim
from backend.evaluation.metrics import calculate_metrics
from backend.evaluation.citation_validator import validate_citations

DATASET_PATH = Path(__file__).parent / "dataset.json"
REPORT_PATH = Path(__file__).parent / "evaluation_report.json"


def run_evaluation(limit=None):

    dataset = json.loads(DATASET_PATH.read_text())

    if limit is not None:
        dataset = dataset[:limit]

    actual = []
    predicted = []
    results = []
    errors = []

    start = time.perf_counter()

    for item in dataset:

        claim = item["claim"]
        expected = item["expected_verdict"]

        print("\nEvaluating:", claim)

        claim_start = time.perf_counter()

        try:
            result = verify_claim(claim)

            verdicts = result["final_verdicts"]["verdicts"]

            if len(verdicts) != 1:
                raise ValueError("Expected exactly one verdict")

            prediction = verdicts[0]["verdict"]
            citations = validate_citations(result)

            elapsed = round(
                time.perf_counter() - claim_start, 2
            )

            actual.append(expected)
            predicted.append(prediction)

            results.append({
                "claim": claim,
                "expected_verdict": expected,
                "predicted_verdict": prediction,
                "correct": expected == prediction,
                "execution_time": elapsed,
                "research_attempts": result.get(
                    "research_attempts", 0
                ),
                "citations": citations
            })

            print("Expected:", expected)
            print("Predicted:", prediction)
            print("Execution Time:", elapsed, "seconds")

        except Exception as e:
            errors.append({
                "claim": claim,
                "error": type(e).__name__
            })

            print("Evaluation failed:", type(e).__name__)

    total = sum(
        r["citations"]["total_citations"]
        for r in results
    )

    valid = sum(
        r["citations"]["valid_citations"]
        for r in results
    )

    report = {
        "total_dataset_samples": len(dataset),
        "successful_evaluations": len(results),
        "failed_evaluations": len(errors),

        "metrics": calculate_metrics(actual, predicted)
        if actual else None,

        "end_to_end_accuracy": round(
            sum(r["correct"] for r in results)
            / len(dataset), 4
        ) if dataset else None,

        "citation_metrics": {
            "total_citations": total,
            "valid_citations": valid,
            "citation_validity": round(valid / total, 4)
            if total else None
        },

        "average_execution_time": round(
            sum(r["execution_time"] for r in results)
            / len(results), 2
        ) if results else None,

        "total_execution_time": round(
            time.perf_counter() - start, 2
        ),

        "results": results,
        "errors": errors
    }

    REPORT_PATH.write_text(
        json.dumps(report, indent=4)
    )

    return report


if __name__ == "__main__":

    parser = argparse.ArgumentParser()
    parser.add_argument("--limit", type=int)
    args = parser.parse_args()

    report = run_evaluation(args.limit)

    print("\n===== EVALUATION REPORT =====")
    print(json.dumps(report, indent=4))
    print("\nReport saved:", REPORT_PATH)
