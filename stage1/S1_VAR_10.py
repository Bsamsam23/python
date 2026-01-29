# S1_VAR_10.py
def inspect(v):
  try:
    is_iter = bool(iter(v))
  except TypeError:
    is_iter = False

  return {
      "type_name": type(v).__name__,
      "is_none": v is None,
      "is_callable": callable(v),
      "is_iterable": is_iter,
      "truthy": bool(v)
  }


vals = [None, 42, "str", [1, 2], print, (1, 2), {"a": 1}]
import pprint

pprint.pprint(inspect(None))
pprint.pprint(inspect([1, 2]))
