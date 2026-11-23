class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        result = []
        count = 0
        for i in range(len(nums)):
            if i == 0:
                if nums[i] == 1:
                    count += 1
            else:
                if nums[i] != 0:
                    count += 1
                else:
                    result.append(count)
                    count = 0
        result.append(count)
        return max(result)
