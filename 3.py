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
print(r.hgetall("user:1"))

r.rpush("cart","milk")
r.rpush("cart", "Bread")
r.rpush("cart", "Eggs")

print(r.lrange("cart",0,-1))

r.sadd("skills", "Python")
r.sadd("skills", "Redis")
r.sadd("skills", "Docker")
r.sadd("skills", "Python")

print(r.smembers("skills"))