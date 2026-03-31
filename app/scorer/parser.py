import re


def parse_llm_output(text, original_papers):
    parsed = []

    # remove extra trailing text
    text = re.split(r"\nThese", text)[0]

    pattern = r"\d+\.\s+(?:\*\*)?Title:(?:\*\*)?\s*(.*?)\n(?:\*\*)?Reason:(?:\*\*)?\s*(.*?)(?=\n\d+\.|\Z)"

    matches = re.findall(pattern, text, re.DOTALL)

    for title, reason in matches:
        title = title.strip()
        reason = reason.strip()

        # 🔥 Match with original papers
        matched_link = "N/A"

        for paper in original_papers:
            if title.lower() in paper.title.lower():
                matched_link = paper.pdf_link
                break

        parsed.append({
            "title": title,
            "reason": reason,
            "link": matched_link
        })

    return parsed