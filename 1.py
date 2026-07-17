import redis 
r = redis.Redis(
    host="localhost",
    port = 6379,
    decode_responses = True

    )


r.set("otp","123456",ex=2)
print(r.get("otp"))
print(r.ttl("otp"))




# r.set("city", "Nagpur")
# r.set("course", "Python Backend")
# r.set("company", "Google")
# r.set("name","Buddy")
# print("Connected Successfully")
# print(r.ping())
# print(r.get("name"))
# print(r.keys("*"))
# print(r.get("city"))
# print(r.get("course"))
# print(r.get("company"))