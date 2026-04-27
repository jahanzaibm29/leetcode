class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        r=0
        l=0
        while l<len(nums):
            print("l :",l)
            print("r :",r)
            if nums[l] != val:
                nums[r]=nums[l]
                r +=1
            l+=1
        return r