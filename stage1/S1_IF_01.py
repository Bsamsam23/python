# S1_IF_01.py
def shipping_cost(weight_kg, is_member):
  if not isinstance(weight_kg, (int, float)) or weight_kg <= 0:
    return None

  cost = 0
  if weight_kg <= 1:
    cost = 10
  elif weight_kg <= 5:
    cost = 20
  else:
    cost = 30

  if is_member:
    cost *= 0.8
  return cost


tests = [(0.5, False), (1, False), (5, True), (6, False), (-1, False),
         ("x", True)]
for w, m in tests:
  print(f"W:{w}, M:{m} -> {shipping_cost(w, m)}")
