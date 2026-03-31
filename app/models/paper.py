from dataclasses import dataclass

@dataclass
class Paper:
    title: str
    link: str
    pdf_link: str
    summary: str
    published: str
    source: str
    fetched_at: str