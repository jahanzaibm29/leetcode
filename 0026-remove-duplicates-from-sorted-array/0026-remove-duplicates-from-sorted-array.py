# class Solution:
#     def removeDuplicates(self, nums: List[int]) -> int:
#         arr=[]
#         r=0
#         l=1
#         while r<l and l<len(nums):
#             print("log 0: r = ",r)
#             print("log 0: l = ",l)

#             if nums[r]==nums[l] and l < len(nums):
#                 print("log 1: duplicate")
#                 l+=1
#             elif nums[r] != nums[l]:
#                 print("log 2.0 : ",nums[r])
#                 print("log 2.1 : ",nums[l])
#                 arr.append(nums[r])
#                 arr.append(nums[l])
#                 r+=1
#                 l+=1
#         print(arr)
#         return len(arr)
class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        if not nums:
            return 0

        r = 0  # slow pointer

        for l in range(1, len(nums)):  # fast pointer
            if nums[l] != nums[r]:
                r += 1
                nums[r] = nums[l]

        return r + 1