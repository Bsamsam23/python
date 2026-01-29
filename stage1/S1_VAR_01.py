# S1_VAR_01.py
import types

v_int = 10
v_float = 10.5
v_str = "hello"
v_bool = True
v_none = None
v_list = [1, 2]
v_tuple = (1, 2)
v_dict = {"k": "v"}
v_set = {1, 2}
v_func = lambda x: x

values = [("v_int", v_int), ("v_float", v_float), ("v_str", v_str),
          ("v_bool", v_bool), ("v_none", v_none), ("v_list", v_list),
          ("v_tuple", v_tuple), ("v_dict", v_dict), ("v_set", v_set),
          ("v_func", v_func)]

print(f"{'Name':<10} | {'Value':<15} | {'Type':<20}")
print("-" * 50)
for name, val in values:
  print(f"{name:<10} | {str(val):<15} | {type(val).__name__:<20}")
