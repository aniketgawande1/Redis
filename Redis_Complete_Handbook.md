# Redis Complete Handbook (Condensed)

> A practical all-in-one Redis guide for Python backend developers.

## 1. What is Redis?

Redis (Remote Dictionary Server) is an **in-memory NoSQL key-value
database**. It stores data in RAM, making it extremely fast. It is
commonly used for caching, session storage, queues, rate limiting,
leaderboards, Pub/Sub, and more.

### Why Redis?

-   Extremely fast (RAM)
-   Simple key-value model
-   Rich data structures
-   Automatic expiration (TTL)
-   High availability and clustering support

------------------------------------------------------------------------

## 2. Architecture

``` text
Client
   |
Python/FastAPI
   |
Redis (RAM)
   |
MySQL/PostgreSQL
```

Redis is usually **not** the source of truth. Permanent data lives in
SQL databases.

------------------------------------------------------------------------

## 3. Installation

``` bash
sudo dnf install redis -y
sudo systemctl enable redis
sudo systemctl start redis

redis-cli
PING
```

------------------------------------------------------------------------

## 4. Core CLI Commands

``` text
PING
SET key value
GET key
DEL key
EXISTS key
KEYS *
TTL key
EXPIRE key 60
FLUSHDB
```

------------------------------------------------------------------------

## 5. Python Setup

``` python
import redis

r = redis.Redis(
    host="localhost",
    port=6379,
    decode_responses=True
)
```

------------------------------------------------------------------------

## 6. String

``` python
r.set("name","Buddy")
print(r.get("name"))
r.delete("name")
r.expire("otp",60)
print(r.ttl("otp"))
```

Uses: - OTP - Cache - Session ID - JWT - Tokens

Complexity: - SET O(1) - GET O(1)

------------------------------------------------------------------------

## 7. Hash

``` python
r.hset("user:1",mapping={
 "name":"Buddy",
 "age":20,
 "city":"Nagpur"
})

r.hget("user:1","name")
r.hgetall("user:1")
r.hkeys("user:1")
r.hvals("user:1")
r.hdel("user:1","city")
```

Use: - User profiles - Product details

------------------------------------------------------------------------

## 8. List

``` python
r.lpush("queue","job1")
r.rpush("queue","job2")
r.lpop("queue")
r.rpop("queue")
r.lrange("queue",0,-1)
r.llen("queue")
```

Use: - Queues - Shopping carts - Recent searches - Chat

------------------------------------------------------------------------

## 9. Set

``` python
r.sadd("skills","Python")
r.smembers("skills")
r.sismember("skills","Python")
r.srem("skills","Python")
```

Use: - Tags - Permissions - Unique users

------------------------------------------------------------------------

## 10. Sorted Set

``` python
r.zadd("leaderboard",{
 "Buddy":95,
 "Alex":88
})

r.zscore("leaderboard","Buddy")
r.zrevrange("leaderboard",0,9,withscores=True)
r.zrank("leaderboard","Alex")
r.zrevrank("leaderboard","Buddy")
```

Use: - Leaderboards - Trending content - Rankings

------------------------------------------------------------------------

## 11. Cache

Flow

``` text
Request
 |
Redis?
 | \
Hit Miss
 |    \
Return Database
      |
      Redis
      |
    Return
```

Cache Hit = data found.

Cache Miss = fetch DB then store in Redis.

Example:

``` python
import json

key="product:1"

cached=r.get(key)

if cached:
    product=json.loads(cached)
else:
    product={"name":"Laptop","price":65000}
    r.set(key,json.dumps(product),ex=300)
```

------------------------------------------------------------------------

## 12. Session

``` python
r.hset("session:abc123",mapping={
"id":101,
"name":"Buddy"
})
r.expire("session:abc123",1800)
```

Use: - Login - Authentication

------------------------------------------------------------------------

## 13. OTP

``` python
r.set("otp:9876543210","456123",ex=300)
```

Verify then delete.

------------------------------------------------------------------------

## 14. Rate Limiting

``` python
count=r.incr("ip:1")

if count==1:
    r.expire("ip:1",60)

if count>100:
    print("429 Too Many Requests")
```

------------------------------------------------------------------------

## 15. Pub/Sub

Publisher

↓

Redis

↓

Subscribers

Use: - Notifications - Live chat

Commands:

``` text
PUBLISH
SUBSCRIBE
```

------------------------------------------------------------------------

## 16. Streams

Persistent event log.

Use: - Event-driven systems - Job processing

Commands:

``` text
XADD
XREAD
XGROUP
```

------------------------------------------------------------------------

## 17. Transactions

``` text
MULTI
SET a 1
SET b 2
EXEC
```

Python:

``` python
pipe=r.pipeline()
pipe.set("a",1)
pipe.set("b",2)
pipe.execute()
```

------------------------------------------------------------------------

## 18. Persistence

### RDB

Snapshot backup.

Pros: - Small - Fast restore

Cons: - Possible recent data loss.

### AOF

Logs every write.

Pros: - Better durability.

Cons: - Larger file.

------------------------------------------------------------------------

## 19. Replication

``` text
Master

↓

Replica 1

Replica 2
```

Read scaling and redundancy.

------------------------------------------------------------------------

## 20. Sentinel

Provides: - Monitoring - Automatic failover - High availability

------------------------------------------------------------------------

## 21. Cluster

Distributes data across multiple nodes.

Benefits: - Horizontal scaling - Fault tolerance

------------------------------------------------------------------------

## 22. Eviction Policies

-   noeviction
-   allkeys-lru
-   volatile-lru
-   allkeys-lfu
-   volatile-ttl

------------------------------------------------------------------------

## 23. Common Use Cases

-   Cache
-   Session store
-   OTP
-   Rate limiting
-   Leaderboards
-   Shopping cart
-   Queue
-   Notifications
-   Chat
-   Analytics

------------------------------------------------------------------------

## 24. Redis vs PostgreSQL

  Redis       PostgreSQL
  ----------- -------------------
  RAM         Disk
  Very Fast   Slower
  Cache       Permanent Storage
  NoSQL       SQL

Use Redis **with** SQL, not instead of it.

------------------------------------------------------------------------

## 25. Best Practices

-   Set TTL for temporary data.
-   Use meaningful key names (`user:1`, `product:42`).
-   Avoid `KEYS *` in production.
-   Serialize objects with JSON.
-   Monitor memory.
-   Use connection pools.
-   Cache only frequently accessed data.
-   Invalidate cache after DB updates.

------------------------------------------------------------------------

## 26. Interview Questions

1.  What is Redis?
2.  Why is Redis fast?
3.  Cache Hit vs Cache Miss?
4.  Why use TTL?
5.  Redis vs Memcached?
6.  Hash vs String?
7.  Sessions vs JWT?
8.  RDB vs AOF?
9.  Replication vs Cluster?
10. When should Redis not be used?

------------------------------------------------------------------------

## 27. Mini Projects

-   Product Cache API
-   OTP Service
-   Session Manager
-   Rate Limiter
-   Chat Pub/Sub
-   Leaderboard
-   URL Shortener
-   Background Job Queue

------------------------------------------------------------------------

## 28. Learning Order

1.  Basics
2.  CLI
3.  Python
4.  Data Structures
5.  Cache
6.  Sessions
7.  OTP
8.  Rate Limiting
9.  Pub/Sub
10. Streams
11. Transactions
12. Persistence
13. Replication
14. Sentinel
15. Cluster

------------------------------------------------------------------------

## Cheat Sheet

``` text
SET GET DEL
EXPIRE TTL
HSET HGET HGETALL
LPUSH RPUSH LPOP RPOP
SADD SMEMBERS
ZADD ZREVRANGE
INCR
MULTI EXEC
PUBLISH SUBSCRIBE
```

## Summary

Redis is an in-memory data store used to make backend systems faster and
more scalable. It excels at caching, temporary storage, messaging, and
real-time workloads while working alongside databases like PostgreSQL or
MySQL.
