user_description = (
    "I need wireless headphones with good sound quality "
    "and noise cancellation for listening to music."
)

user_embedding = model.encode(
    user_description,
    convert_to_tensor=True
)

similarities = util.cos_sim(
    user_embedding,
    product_embeddings
)[0]

top_products = similarities.topk(3)

print("User Product Description:")
print(user_description)

print("\nTop 3 Recommended Products:")
print("-" * 60)

for rank, (score, index) in enumerate(
    zip(top_products.values, top_products.indices),
    start=1
):
    print(f"{rank}. {products[index]}")
    print(f"   Similarity Score: {score.item():.4f}")