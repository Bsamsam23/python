# S3_DICT_01.py
def get_path(obj, path, fallback):
  keys = path.split('.')
  current = obj
  for key in keys:
    if not isinstance(current, dict) or key not in current:
      return fallback
    current = current[key]
  return current


data = {"a": {"b": {"c": 42}}}
print(get_path(data, "a.b.c", 0))
print(get_path(data, "a.x.y", 99))
