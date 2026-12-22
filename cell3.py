queries = [
    "I cannot remember my login password",
    "How many days can I take leave?",
    "When do employees receive their salary?"
]

for query in queries:

    query_embedding = model.encode(
        query,
        convert_to_tensor=True
    )

    similarities = util.cos_sim(
        query_embedding,
        faq_embeddings
    )[0]

    top_results = similarities.topk(3)

    print("\nSearch Query:", query)
    print("-" * 60)

    for score, index in zip(
        top_results.values,
        top_results.indices
    ):
        print(f"FAQ: {faqs[index]}")
        print(f"Similarity Score: {score.item():.4f}")
        print()