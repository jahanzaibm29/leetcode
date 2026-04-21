class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashMap = {}
        for index,num in enumerate(nums):
            comp = target - num
            if comp in hashMap:
                return hashMap[comp],index
            else:
                hashMap[num]=index

        