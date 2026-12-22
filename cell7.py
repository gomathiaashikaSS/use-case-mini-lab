headline_embeddings = model.encode(
    headlines,
    convert_to_numpy=True
)

kmeans = KMeans(
    n_clusters=6,
    random_state=42,
    n_init=10
)

clusters = kmeans.fit_predict(headline_embeddings)

cluster_names = {
    0: "Artificial Intelligence",
    1: "Finance and Stock Market",
    2: "Sports",
    3: "Science and Space",
    4: "Education",
    5: "Healthcare"
}

results = pd.DataFrame({
    "Headline": headlines,
    "Cluster Number": clusters
})

results["Cluster Name"] = results["Cluster Number"].map(
    cluster_names
)

print(results.to_string(index=False))