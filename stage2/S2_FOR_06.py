# S2_FOR_06.py
def sum_nested(matrix):
  total = 0
  for row in matrix:
    if not isinstance(row, list):
      return None
    for num in row:
      total += num
  return total


print(sum_nested([[1, 2], [3, 4], [5]]))
print(sum_nested([1, 2, 3]))
