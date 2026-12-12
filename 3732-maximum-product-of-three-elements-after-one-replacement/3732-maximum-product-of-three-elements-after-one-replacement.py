import heapq
class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        dup=nums.copy()
        nums=[]
        for item in dup:
            heapq.heappush_max(nums,abs(item))        
        print(nums)   
        largest = heapq.heappop_max(nums)
        print("largest : ",largest)
        secondlargest = heapq.heappop_max(nums)
        print("2nd largest : ",secondlargest)
        
        prod=1
        if secondlargest == 0:
            prod = abs(prod*10**5*largest*heapq.heappop_max(nums))
        else:
            prod = abs(largest*secondlargest*10**5)
        return prod