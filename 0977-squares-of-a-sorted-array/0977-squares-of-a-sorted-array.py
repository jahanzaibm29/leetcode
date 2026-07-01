class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:
        left,right=0,len(nums)-1
        k=len(nums)-1
        newArr=[0]*len(nums)
        while left<=right:
            lsq = nums[left]*nums[left]
            rsq = nums[right]*nums[right]
            if lsq >rsq:
                newArr[k]=lsq
                left+=1
            else:
                newArr[k]=rsq
                right-=1
            k-=1
        print(newArr)
        return newArr 
            

