import requests
import sqlite3

def run_pipeline(url):
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    users = response.json()

    db = sqlite3.connect("shop.db")
    db.execute("create table if not exists users (name text, email text)")
    db.execute("delete from users")

    for user in users:
        db.execute("insert into users values (?, ?)",
                   (user["name"], user["email"]))

    db.commit()

    for row in db.execute("select count(*) from users"):
        print("users loaded:", row[0])
    
    for user in users:
                   print((user["name"], user["email"]))
    db.close()

run_pipeline("https://jsonplaceholder.typicode.com/users")
