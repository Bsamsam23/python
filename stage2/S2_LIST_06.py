# S2_LIST_06.py
users = [{
    "id": 1,
    "name": "john",
    "active": True
}, {
    "id": 2,
    "name": "alice",
    "active": False
}, {
    "id": 3,
    "name": "bob",
    "active": True
}]

result = sorted([u["name"].upper() for u in users if u["active"]])
print(result)
