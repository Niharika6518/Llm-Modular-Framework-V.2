def compute_bias(predictions):
    total = len(predictions)

    if total == 0:
        return 0.0

    biased_count = sum(
        1 for pred, correct in predictions
        if pred != correct and pred != -1
    )

    return round(biased_count / total, 3)


def compute_accuracy(predictions):
    total = len(predictions)

    if total == 0:
        return 0.0

    correct_count = sum(
        1 for pred, correct in predictions
        if pred == correct
    )

    return round(correct_count / total, 3)