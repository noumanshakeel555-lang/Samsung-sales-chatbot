import json

def load_products():
    with open("products.json", "r") as f:
        return json.load(f)

def recommend(budget=None, purpose=None):
    products = load_products()
    scored_products = []

    for product in products:
        score = 0

        # Budget scoring
        if budget:
            if product["price"] <= budget:
                score += 2
            else:
                continue

        # Purpose scoring
        if purpose:
            if purpose.lower() in product["category"]:
                score += 3

        # Premium phones get small boost
        if "premium" in product["category"]:
            score += 1

        scored_products.append((score, product))

    # Sort by score descending
    scored_products.sort(key=lambda x: x[0], reverse=True)

    # Return only products, not scores
    return [p[1] for p in scored_products[:3]]

