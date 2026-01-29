# S3_DICT_06.py
def group_by(items, key):
  res = {}
  for item in items:
    val = item[key]
    if val not in res:
      res[val] = []
    res[val].append(item)
  return res


users = [{
    "age": 20,
    "name": "A"
}, {
    "age": 20,
    "name": "B"
}, {
    "age": 30,
    "name": "C"
}]
import pprint

pprint.pprint(group_by(users, "age"))
