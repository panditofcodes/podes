from app.services.knowledge_service import KnowledgeService


knowledge = KnowledgeService()

print("Total documents:", len(knowledge.get_all_documents()))

queries = [
    "ERPNext implementation",
    "HRMS payroll attendance",
    "Python JavaScript technical skills",
    "business automation",
    "late early attendance deduction",
    "Tally integration",
    "custom Frappe applications",
]

for query in queries:

    print("\n" + "=" * 70)
    print("QUERY:", query)

    results = knowledge.search(query, limit=3)

    if not results:
        print("No relevant information found.")
        continue

    for result in results:
        print(f"\nDocument: {result['name']}")
        print(f"Section: {result['heading']}")
        print(f"Score: {result['score']}")
        print(f"Content:\n{result['content'][:400]}")