class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        left = 0
        num_locations = {num: idx for idx, num in enumerate(nums)}
        while left < len(operations):
            op = operations[left]
            index = num_locations[op[0]]
            if index>=0:
                num_locations[op[1]] = num_locations.pop(nums[index])
                nums[index] = op[1]
                
            left += 1
        return nums
