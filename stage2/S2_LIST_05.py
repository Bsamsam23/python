# S2_LIST_05.py
def stats(nums):
  if not nums: return None
  return {
      "min": min(nums),
      "max": max(nums),
      "avg": sum(nums) / len(nums),
      "sum": sum(nums)
  }


import pprint

pprint.pprint(stats([1, 2, 3, 4, 5]))
pprint.pprint(stats([]))
