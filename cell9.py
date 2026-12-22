products = [
    "Wireless Bluetooth headphones with noise cancellation",
    "Wireless earbuds with high quality sound",
    "Smart watch with fitness tracking and heart rate monitor",
    "Fitness band for tracking daily activities",
    "Laptop with Intel processor and 16GB RAM",
    "Gaming laptop with powerful graphics card",
    "Smartphone with advanced camera and large battery",
    "Android mobile phone with fast charging",
    "Mechanical keyboard for gaming and typing",
    "Wireless computer mouse with ergonomic design",
    "Portable Bluetooth speaker with deep bass",
    "Smart television with 4K display",
    "Digital camera with high resolution lens",
    "Tablet with touchscreen and stylus support",
    "Power bank with fast charging technology"
]

product_embeddings = model.encode(
    products,
    convert_to_tensor=True
)

print("Total products:", len(products))