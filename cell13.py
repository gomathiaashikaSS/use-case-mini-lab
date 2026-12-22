summary = pd.DataFrame({
    "Mini-Lab": [
        "Semantic Search",
        "Duplicate Detection",
        "Clustering",
        "Recommendation"
    ],
    "Input": [
        "15 FAQ entries",
        "12 customer complaints",
        "30 headlines",
        "15 products"
    ],
    "Output": [
        "Top 3 results for 3 queries",
        "Near-duplicate complaint pairs",
        "6 K-Means clusters",
        "Top 3 similar products"
    ]
})

print(summary.to_string(index=False))
print("\nAll 4 Use Cases Mini-Labs Completed!")