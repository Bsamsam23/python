# S3_LAM_05.py
def at_least(min_val):
  return lambda v: v >= min_val


is_adult = at_least(18)
print([10, 15, 20].filter(is_adult) if hasattr(list, 'filter') else list(
    filter(is_adult, [10, 15, 20])))
# Standard python doesn't have list.filter, used global filter
