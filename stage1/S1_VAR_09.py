# S1_VAR_09.py
def add(a: int, b: int) -> int:
  return a + b


print(add(5, 10))  # 15
print(add("5", "10"))  # "510" (Type hints are not enforced at runtime!)
# Comment: Type hints are for tooling/readability, not automatic runtime checks.
