import redis
import json
from redis.exceptions import ConnectionError

def connect_redis():
    try:
        r = redis.Redis(host="localhost", port=6379, db=0, decode_responses=True)
        r.ping()
        print("✅ Successfully connected to Redis!")
        return r
    except ConnectionError:
        print("❌ Redis Server is not running.")
        raise SystemExit

def string_crud(r):
    print("\n========== STRING CRUD ==========")
    r.set("status","active")
    print("CREATE :", r.get("status"))
    print("READ   :", r.get("status"))
    r.set("status","set")
    print("UPDATE :", r.get("status"))
    r.set("temp","delete_me")
    r.delete("temp")
    print("DELETE : temp key deleted")
    return r.get("status")

def hash_crud(r):
    print("\n========== HASH CRUD ==========")
    key="user:101"
    r.hset(key,mapping={"name":"Kulvanth","age":"22","city":"Hyderabad","email":"kulvanth@example.com","role":"Intern"})
    print("CREATE :",r.hgetall(key))
    print("READ   :",r.hget(key,"name"))
    r.hset(key,"role","Python Developer")
    print("UPDATE :",r.hget(key,"role"))
    r.hset(key,"temp","x")
    r.hdel(key,"temp")
    print("DELETE : temp field removed")
    return r.hlen(key)

def list_crud(r):
    print("\n========== LIST CRUD ==========")
    key="tasks"
    r.delete(key)
    for i in range(1,11):
        r.rpush(key,f"Task {i}")
    print("CREATE :",r.lrange(key,0,-1))
    print("READ   :",r.lindex(key,0))
    r.lset(key,0,"Updated Task")
    print("UPDATE :",r.lrange(key,0,-1))
    removed=r.lpop(key)
    print("DELETE :",removed)
    r.lpush(key,"Updated Task")
    return r.llen(key)

def set_crud(r):
    print("\n========== SET CRUD ==========")
    key="skills"
    r.delete(key)
    r.sadd(key,"Python","Redis","HTML","CSS")
    print("CREATE :",r.smembers(key))
    print("READ   :",r.smembers(key))
    r.sadd(key,"Docker")
    print("UPDATE :",r.smembers(key))
    r.srem(key,"CSS")
    print("DELETE :",r.smembers(key))

def main():
    r=connect_redis()
    string_status=""
    hash_fields=0
    list_length=0
    while True:
        print("\n===================================")
        print("       REDIS CRUD MENU")
        print("===================================")
        print("1. String CRUD")
        print("2. Hash CRUD")
        print("3. List CRUD")
        print("4. Set CRUD")
        print("5. Show Assignment Output")
        print("6. Exit")
        choice=input("\nEnter your choice: ")
        if choice=="1":
            string_status=string_crud(r)
        elif choice=="2":
            hash_fields=hash_crud(r)
        elif choice=="3":
            list_length=list_crud(r)
        elif choice=="4":
            set_crud(r)
        elif choice=="5":
            print("\n========== REQUIRED OUTPUT ==========")
            print(json.dumps({
                "string_status":string_status,
                "hash_fields":hash_fields,
                "list_length":list_length
            },indent=4))
        elif choice=="6":
            print("Thank you!")
            break
        else:
            print("Invalid choice.")

if __name__=="__main__":
    main()