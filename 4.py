database = {
    1: {
        "name": "Laptop",
        "price": 65000
    },
    2: {
        "name": "Phone",
        "price": 30000
    }
}


import redis

r = redis.Redis(
    host="localhost",
    port=6379,
    decode_responses=True
)


import json

product_id = 1

key = f"product:{product_id}"

cached = r.get(key)

if cached:
    print("Cache Hit")
    product =json.load(cached)
else:
    print("Cache Miss")
    product = database.get(product_id)

    if product :
        r.set(key, json.dumps(product), ex= 60)
    else:
        print('Product not found')

print(product)