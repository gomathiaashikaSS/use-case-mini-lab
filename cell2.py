faqs = [
    "How can I reset my account password?",
    "How do I change my login password?",
    "What should I do if I forget my password?",
    "How can I apply for annual leave?",
    "What is the company's leave policy?",
    "How many casual leaves are available?",
    "How can I check my monthly salary?",
    "When will the salary be credited?",
    "How do I download my payslip?",
    "How can I contact customer support?",
    "What are the office working hours?",
    "Is remote work available for employees?",
    "How do I update my personal details?",
    "How can I register for health insurance?",
    "What should I do if my account is locked?"
]

faq_embeddings = model.encode(
    faqs,
    convert_to_tensor=True
)

print("Total FAQ entries:", len(faqs))