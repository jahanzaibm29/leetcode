class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n=len(nums)
        if n==1: return 0
        left=0
        minAverage=math.inf
        index=-1
        totalSum=sum(nums)
        leftSum=0
        while left<=n-1:
            lower=0
            upper=0
            leftSum+=nums[left]
            lower = leftSum//(left+1)
            if left == n-1:upper=0
            else:
                upper=totalSum-leftSum
                upper = upper//(n-left-1)

            average=abs(lower-upper)
            if average < minAverage:
                minAverage = average
                index=left
            left+=1
        return index