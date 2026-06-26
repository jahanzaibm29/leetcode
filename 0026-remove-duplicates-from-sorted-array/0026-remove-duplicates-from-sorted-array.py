class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        l = 0
       
        for i in range(len(nums)):
            if nums[l] ==nums[i]:
                continue
            else:
                l +=1
                nums[l]=nums[i]
        return l+1
