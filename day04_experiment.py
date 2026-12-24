from studybuddy.chains import explain_chain, study_chain

if __name__ == "__main__":
    print("=== Single invoke: explain_chain ===")
    sample = explain_chain.invoke({"level": "school", "topic": "compound interest"})
    print(sample)
    print("\n" + "=" * 50 + "\n")

    print("=== Batch run: study_chain (3 topics) ===")
    topics = [
        {"level": "college", "topic": "SIP (Systematic Investment Plan)"},
        {"level": "college", "topic": "Emergency Fund"},
        {"level": "college", "topic": "Credit Score (CIBIL)"},
    ]

    results = study_chain.batch(topics)
    for item, output in zip(topics, results):
        print(f"Topic: {item['topic']} (Level: {item['level']})")
        print(output)
        print("-" * 40)