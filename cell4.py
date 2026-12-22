complaints = [
    "My order has not been delivered yet.",
    "I have still not received my order.",
    "The delivery of my package is delayed.",
    "I was charged twice for the same purchase.",
    "My payment was deducted two times.",
    "The payment has been debited twice.",
    "The product I received is damaged.",
    "My delivered item is broken.",
    "I received a defective product.",
    "I cannot log into my account.",
    "I am unable to sign in to my account.",
    "My account login is not working."
]

complaint_embeddings = model.encode(
    complaints,
    convert_to_tensor=True
)

print("Total complaints:", len(complaints))