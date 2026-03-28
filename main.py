from services.text_to_sql import run_text_to_sql_pipeline

print("=" * 50)
print("  Azure SQL Chatbot")
print("  Type 'exit' or 'quit' to stop")
print("=" * 50)

while True:
    print()
    question = input("You: ").strip()

    if not question:
        continue

    if question.lower() in ("exit", "quit"):
        print("Goodbye!")
        break

    result = run_text_to_sql_pipeline(question)

    print("\nQuery Type:", result.get("query_type", "N/A"))

    sql = result.get("sql")
    if sql:
        print("\nGenerated SQL:")
        print(sql)

    print("\nAnswer:")
    print(result.get("answer", "N/A"))

    rows = result.get("rows", [])
    if rows:
        print("\nRaw Results:")
        for row in rows:
            print(row)

    print("\n" + "-" * 50)