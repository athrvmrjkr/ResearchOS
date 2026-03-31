import requests

OLLAMA_URL = "http://localhost:11434/api/generate"


def build_prompt(papers):
    prompt = """You are an AI research assistant.

Select ONLY the BEST 3 papers.

STRICT RULES:
- Return ONLY 3 papers
- DO NOT add any explanation before or after
- ONLY follow the format below

FORMAT:

1. Title: <paper title>
Reason: <one short line>

2. Title: <paper title>
Reason: <one short line>

3. Title: <paper title>
Reason: <one short line>

PAPERS:
"""

    for i, paper in enumerate(papers, 1):
        prompt += f"""
{i}. Title: {paper.title}
Summary: {paper.summary[:300]}
"""

    return prompt


def rank_with_llm(papers, model="llama3"):
    prompt = build_prompt(papers)

    try:
        response = requests.post(
            OLLAMA_URL,
            json={
                "model": model,
                "prompt": prompt,
                "stream": False
            }
        )

        data = response.json()

        if "response" in data:
            return data["response"].strip()
        else:
            print("⚠️ Unexpected LLM response:", data)
            return "LLM error"

    except Exception as e:
        return f"❌ LLM Error: {str(e)}"