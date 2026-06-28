# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        left =0
        right = n
        baddie=0
        while left<=right:
            mid = (left+right)//2
            print(isBadVersion(mid))
            if isBadVersion(mid):
                baddie = mid
                right = mid-1
            else:
                left=mid+1
        return baddie