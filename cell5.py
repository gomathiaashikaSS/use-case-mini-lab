threshold = 0.75

similarity_matrix = util.cos_sim(
    complaint_embeddings,
    complaint_embeddings
)

print("Duplicate Detection Threshold:", threshold)
print("\nNear Duplicate Complaints:")
print("-" * 70)

duplicate_pairs = []

for i in range(len(complaints)):
    for j in range(i + 1, len(complaints)):

        score = similarity_matrix[i][j].item()

        if score >= threshold:

            duplicate_pairs.append((i, j, score))

            print(f"Complaint {i+1}: {complaints[i]}")
            print(f"Complaint {j+1}: {complaints[j]}")
            print(f"Similarity: {score:.4f}")
            print()

print("Total near-duplicate pairs:", len(duplicate_pairs))