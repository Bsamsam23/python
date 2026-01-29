# S1_VAR_08.py
large_int = 10**100
print(f"Type: {type(large_int).__name__}")
print(f"Digits: {len(str(large_int))}")

large_float = float(10**100)
print(f"Type: {type(large_float).__name__}")
print(f"Float value (inf): {large_float}")
# Comment: Integers have arbitrary precision. Floats lose precision quickly and become 'inf'.
