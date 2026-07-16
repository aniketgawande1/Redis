import redis 
r = redis.Redis(
    host ="localhost",
    port = 6379,
    decode_responses = True

)

r.hset (
    "user:1",
    mapping={
        "name":"Buddy",
        "age": 34,
        "city": "Nagpur"
    }
)