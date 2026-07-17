import redis


r = redis.Redis(
    host = "localhost",
    port = 6379,
    decode_responses= True
)

session_id = "abc123"

user_id = 101


r.set (
    f"session:{session_id}",
    user_id,
    ex=1000
)
print("Session Created")
print(r.get("session:abc123"))