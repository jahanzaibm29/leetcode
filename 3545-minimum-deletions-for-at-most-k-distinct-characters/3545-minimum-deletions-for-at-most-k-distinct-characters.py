class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        distinct = {}
        for item in s:
            if item in distinct:
                distinct[item] += 1
            else:
                distinct[item] = 1
        for i in range(k):
            if distinct:
                key_of_largest_val = max(distinct, key=distinct.get)
                distinct.pop(key_of_largest_val)
            else: break
        return sum(distinct.values())