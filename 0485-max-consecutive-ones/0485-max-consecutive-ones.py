class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        count = 0
        maxCount = 0
        for i in range(len(nums)):
            if i == 0:
                if nums[i] == 1:
                    count += 1
            else:
                if nums[i] != 0:
                    count += 1
                else:
                    if count > maxCount:
                        maxCount = count
                    count = 0
        if count > maxCount:
            maxCount = count
        return maxCount
