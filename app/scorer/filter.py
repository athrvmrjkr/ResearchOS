def score_paper(paper):
    text = (paper.title + " " + paper.summary).lower()

    score = 0

    # 🔥 Strong keywords
    strong_keywords = [
        "transformer", "llm", "large language model",
        "reinforcement learning", "robot learning",
        "diffusion", "generative", "autonomous"
    ]

    # ⚡ Medium keywords
    medium_keywords = [
        "machine learning", "deep learning",
        "neural", "vision", "nlp", "policy",
        "control", "robotics"
    ]

    # 🧊 Weak keywords
    weak_keywords = [
        "model", "data", "training", "network"
    ]

    for kw in strong_keywords:
        if kw in text:
            score += 3

    for kw in medium_keywords:
        if kw in text:
            score += 2

    for kw in weak_keywords:
        if kw in text:
            score += 1

    # 📉 Penalize irrelevant topics
    bad_keywords = [
        "medical", "disease", "biology", "chemistry",
        "finance", "stock", "quantum chemistry"
    ]

    for kw in bad_keywords:
        if kw in text:
            score -= 3

    return score


def filter_papers(papers, top_n=15):
    scored = []

    for paper in papers:
        score = score_paper(paper)

        if score > 2:
            scored.append((paper, score))

    scored.sort(key=lambda x: x[1], reverse=True)

    return [p[0] for p in scored[:top_n]]