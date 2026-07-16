import redis 
r = redis.Redis(
    host ="localhost",
    port = 6379,
    decode_responses = True

)

database = {
    1:"iphone 16",
    2: "Macbook"
}

product_id = 2

cache_key =f"product:{product_id}"

product = r.get(cache_key)

if product:
    print("Cache  Hit")
    print(f"TTL remaining: {r.ttl(cache_key)} seconds")
    print(product)

else:
    print("cache miss")

    product = database[product_id]

    r.set(cache_key,product, ex=10)
    print(product)