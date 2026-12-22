for cluster_number in sorted(results["Cluster Number"].unique()):

    cluster_data = results[
        results["Cluster Number"] == cluster_number
    ]

    print("\nCluster:", cluster_names[cluster_number])
    print("-" * 60)

    for headline in cluster_data["Headline"]:
        print("-", headline)