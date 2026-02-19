def compute_overall(scores):

    overall = (
        0.4 * scores["technical_score"] +
        0.2 * scores["communication_score"] +
        0.2 * scores["relevance_score"] +
        0.2 * scores["confidence_score"]
    )

    return round(overall, 2)
