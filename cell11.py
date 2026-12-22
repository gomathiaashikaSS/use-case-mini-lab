labelled_pairs = [
    (0, 1, 1),
    (0, 2, 1),
    (0, 3, 0),
    (3, 4, 1),
    (3, 5, 1),
    (3, 6, 0),
    (6, 7, 1),
    (6, 8, 1),
    (6, 9, 0),
    (9, 10, 1),
    (9, 11, 1),
    (1, 4, 0)
]

y_true = []
y_pred = []

threshold = 0.75

for i, j, label in labelled_pairs:

    score = util.cos_sim(
        complaint_embeddings[i],
        complaint_embeddings[j]
    ).item()

    prediction = 1 if score >= threshold else 0

    y_true.append(label)
    y_pred.append(prediction)

    print(
        f"Pair ({i+1}, {j+1}) | "
        f"Actual: {label} | "
        f"Predicted: {prediction} | "
        f"Similarity: {score:.4f}"
    )