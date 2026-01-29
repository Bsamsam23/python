# S3_LAM_06.py
def map_values(d, fn):
  return {k: fn(v) for k, v in d.items()}


print(map_values({"a": 2, "b": 3}, lambda v: v * 10))
