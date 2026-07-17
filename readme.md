# 🚀 Redis Lessons & Reference Guide

Welcome to the **Redis Lessons** repository! This project serves as a practical, hands-on guide to learning and implementing Redis in Python using the `redis-py` library. It covers connection setup, basic key-value operations, cache-aside patterns with expiration (TTL), and working with advanced data structures like Hashes, Lists, and Sets.

---

## 📋 Table of Contents
1. [Prerequisites](#%EF%B8%8F-prerequisites)
2. [Getting Started](#%EF%B8%8F-getting-started)
3. [Lessons Breakdown](#%EF%B8%8F-lessons-breakdown)
   - [Lesson 1: Basic Operations & TTL (`1.py`)](#lesson-1-basic-operations--ttl-1py)
   - [Lesson 2: Cache-Aside Pattern (`2.py`)](#lesson-2-cache-aside-pattern-2py)
   - [Lesson 3: Advanced Data Structures (`3.py`)](#lesson-3-advanced-data-structures-3py)
4. [Redis Method Quick Reference](#%EF%B8%8F-redis-method-quick-reference)

---

## 🛠️ Prerequisites

To run these scripts, you need:
- **Python 3.x**
- **Redis Server** (running locally or via Docker)

### Running Redis via Docker (Recommended)
If you don't have Redis installed locally, you can quickly spin it up using Docker:
```bash
docker run --name redis-local -p 6379:6379 -d redis
```

---

## ⚙️ Getting Started

1. Clone the repository (or navigate to your working directory).
2. Install the required `redis` Python package:
   ```bash
   pip install redis
   ```
3. Ensure your local Redis server is active and accessible on port `6379`.

---

## 🏎️ Lessons Breakdown

### Lesson 1: Basic Operations & TTL (`1.py`)
This script demonstrates how to establish a connection with Redis and perform basic **String** operations. It shows how to store a key with an expiration time (Time to Live - TTL) and retrieve the remaining time.

* **Key Concepts Covered:**
  * Initializing the `redis.Redis` client with `decode_responses=True` to receive responses as Python strings instead of bytes.
  * Setting a key with a TTL in seconds (`ex=2`).
  * Checking the remaining time to live via `ttl()`.

---

### Lesson 2: Cache-Aside Pattern (`2.py`)
This script showcases the classic **Cache-Aside Pattern** (also known as lazy loading). It simulates database querying and utilizes Redis as a fast caching layer to speed up subsequent reads.

* **Workflow:**
  1. Check if the product data exists in the Redis cache.
  2. **Cache Hit**: Serve the product details directly from Redis and display the remaining TTL.
  3. **Cache Miss**: Fetch the product details from the simulated database, save them to Redis with a 10-second TTL, and return them.

---

### Lesson 3: Advanced Data Structures (`3.py`)
Redis is much more than a simple key-value store. This script introduces other powerful data types provided by Redis:

* **Hashes (`hset`, `hgetall`)**: Perfect for storing object structures (e.g., user profiles).
* **Lists (`rpush`, `lrange`)**: Ordered lists of strings, ideal for queues or shopping carts.
* **Sets (`sadd`, `smembers`)**: Collections of unique, unsorted elements, ideal for tags or tracking unique items.

---

## 🗺️ Redis Method Quick Reference

Use the guide below to decide which Redis data type and method fits your specific use case.

| Data Type | Method | Purpose | Time Complexity | Example / Use Case |
| :--- | :--- | :--- | :---: | :--- |
| **String** | `set()` | Store a value | $O(1)$ | OTP, cache |
| **String** | `get()` | Read a value | $O(1)$ | Read cached data |
| **String** | `delete()` | Delete a key | $O(1)$ | Remove session |
| **String** | `expire()` | Set expiry time | $O(1)$ | OTP expires |
| **String** | `ttl()` | Get remaining lifetime | $O(1)$ | Check expiration |
| **Hash** | `hset()` | Store fields | $O(1)$ per field | User profile |
| **Hash** | `hget()` | Read a single field | $O(1)$ | User name |
| **Hash** | `hgetall()` | Read all fields | $O(N)$ | Full profile |
| **List** | `lpush()` / `rpush()` | Add item to list | $O(1)$ | Queue, cart |
| **List** | `lpop()` / `rpop()` | Remove item from list | $O(1)$ | Process queue |
| **List** | `lrange()` | Read items in a range | $O(S+N)$ | View cart |
| **Set** | `sadd()` | Add unique item to set | $O(1)$ | Tags |
| **Set** | `smembers()` | Get all items in set | $O(N)$ | User roles |
| **Set** | `sismember()` | Check set membership | $O(1)$ | Permission check |
| **Sorted Set** | `zadd()` | Add member with score | $O(\log N)$ | Leaderboard |
| **Sorted Set** | `zscore()` | Get member's score | $O(1)$ | Player score |
| **Sorted Set** | `zrevrange()` | Get highest scores | $O(\log N + M)$ | Top 10 players |
| **Sorted Set** | `zrank()` / `zrevrank()` | Get rank of a member | $O(\log N)$ | Player position |
