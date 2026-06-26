from data import orders, products

def get_order(order_id):
    return orders.get(order_id)

def get_product(product_id):
    return products.get(product_id)

def search_products(query):
    result = []

    for pid, product in products.items():
        if query.lower() in product["name"].lower():
            result.append({
                "id": pid,
                **product
            })

    return result