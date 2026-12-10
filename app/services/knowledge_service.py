import re
from pathlib import Path
from collections import Counter


BASE_DIR = Path(__file__).resolve().parents[2]
KNOWLEDGE_DIR = BASE_DIR / "knowledge"

IGNORED_FILES = {"AI_RULES.md"}

STOPWORDS = {
    "a", "an", "the", "is", "are", "was", "were",
    "and", "or", "but", "in", "on", "at", "to",
    "for", "of", "with", "by", "from", "about",
    "what", "who", "where", "when", "how",
    "does", "do", "did", "can", "could", "would",
    "should", "has", "have", "had", "me", "my",
    "his", "her", "their", "your", "i", "he",
    "she", "they", "it", "this", "that",
}


class KnowledgeService:

    def __init__(self):
        self.documents = []
        self.load_knowledge()

    @staticmethod
    def tokenize(text):
        words = re.findall(r"[a-zA-Z0-9+#.]+", text.lower())
        return [word for word in words if word not in STOPWORDS]

    def load_knowledge(self):
        self.documents.clear()

        for file_path in KNOWLEDGE_DIR.rglob("*.md"):

            if file_path.name in IGNORED_FILES:
                continue

            if not file_path.is_file():
                continue

            content = file_path.read_text(
                encoding="utf-8"
            ).strip()

            if not content:
                continue

            sections = []
            current_heading = file_path.stem.replace("_", " ").title()
            current_lines = []

            for line in content.splitlines():

                if line.startswith("#"):
                    if current_lines:
                        section_content = "\n".join(current_lines).strip()

                        if section_content:
                            sections.append({
                                "heading": current_heading,
                                "content": section_content,
                            })

                    current_heading = line.lstrip("#").strip()
                    current_lines = []

                else:
                    current_lines.append(line)

            if current_lines:
                section_content = "\n".join(current_lines).strip()

                if section_content:
                    sections.append({
                        "heading": current_heading,
                        "content": section_content,
                    })

            self.documents.append({
                "name": file_path.stem,
                "path": file_path.relative_to(KNOWLEDGE_DIR).as_posix(),
                "content": content,
                "sections": sections,
            })

    def search(self, query, limit=3):

        query_words = self.tokenize(query)

        if not query_words:
            return []

        query_counts = Counter(query_words)
        results = []

        for document in self.documents:

            for section in document["sections"]:

                content = section["content"]
                heading = section["heading"]

                content_words = Counter(self.tokenize(content))
                heading_words = set(self.tokenize(heading))
                title_words = set(self.tokenize(document["name"]))

                score = 0

                # Match terms in section content
                for word, query_count in query_counts.items():
                    frequency = content_words[word]

                    if frequency:
                        score += min(frequency, 3) * query_count

                    # Heading matches receive extra weight
                    if word in heading_words:
                        score += 4

                    # Document title matches receive extra weight
                    if word in title_words:
                        score += 5

                # Reward exact phrase matches
                normalized_content = " ".join(
                    self.tokenize(content)
                )

                normalized_query = " ".join(query_words)

                if normalized_query in normalized_content:
                    score += 5

                if score > 0:
                    results.append({
                        "name": document["name"],
                        "path": document["path"],
                        "heading": heading,
                        "content": content,
                        "score": score,
                    })

        results.sort(
            key=lambda item: item["score"],
            reverse=True
        )

        return results[:limit]

    def get_all_documents(self):
        return self.documents