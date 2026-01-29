# S2_FOR_05.py
for i in range(1, 11):
  row = ""
  for j in range(1, 11):
    row += f"{i*j:<4}"
  print(row)
