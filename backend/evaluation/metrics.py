from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report
)


def calculate_metrics(actual, predicted):

    if not actual or len(actual) != len(predicted):
        raise ValueError("Invalid evaluation data")

    return {
        "total_samples": len(actual),

        "accuracy": round(
            accuracy_score(actual, predicted), 4
        ),

        "precision": round(
            precision_score(
                actual, predicted,
                average="macro",
                zero_division=0
            ), 4
        ),

        "recall": round(
            recall_score(
                actual, predicted,
                average="macro",
                zero_division=0
            ), 4
        ),

        "f1_score": round(
            f1_score(
                actual, predicted,
                average="macro",
                zero_division=0
            ), 4
        ),

        "classification_report": classification_report(
            actual,
            predicted,
            output_dict=True,
            zero_division=0
        )
    }


if __name__ == "__main__":

    import json

    actual = [
        "FALSE",
        "SUPPORTED",
        "SUPPORTED",
        "FALSE",
        "UNVERIFIED"
    ]

    predicted = [
        "FALSE",
        "SUPPORTED",
        "SUPPORTED",
        "UNVERIFIED",
        "UNVERIFIED"
    ]

    result = calculate_metrics(actual, predicted)

    print(json.dumps(result, indent=4))
