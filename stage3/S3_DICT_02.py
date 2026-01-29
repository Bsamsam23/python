# S3_DICT_02.py
def merge_defaults(defaults, overrides):
  return {**defaults, **overrides}


defaults = {"theme": "dark", "lang": "en"}
overrides = {"lang": "pl", "show": True}
print(merge_defaults(defaults, overrides))
# Shallow merge means nested dicts inside defaults/overrides are linked, not merged recursively.
