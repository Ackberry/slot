from math import isclose

def decide_labels(prediction, *, primary_cutoff, secondary_cutoffs, min_margin):

    selected = prediction["selected"]
    selected_probability = prediction["probabilities"][selected]
    if selected_probability < primary_cutoff:
        return {"status": "needs_review", "reason": "below_primary_cutoff"}



    scores = sorted(prediction["probabilities"].values(), reverse=True)
    top_probability = scores[0]
    runnerUp_probability = scores[1]
    margin = top_probability - runnerUp_probability
    if margin < min_margin and not isclose(margin, min_margin, rel_tol=0.0, abs_tol=1e-12):
        return {"status": "needs_review", "reason": "margin_too_small"}

    secondary_scores = prediction.get("secondary_probabilities", {})
    secondary = []

    for tag, cutoff in secondary_cutoffs.items():
        if tag in secondary_scores and secondary_scores[tag] >= cutoff:
            secondary.append(tag)

    return {"status": "proposed", "primary": selected, "secondary": secondary}