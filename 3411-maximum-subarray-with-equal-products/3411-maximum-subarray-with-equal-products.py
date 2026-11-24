import math

class Solution:
    def maxLength(self, nums: List[int]) -> int:
        maxCount = 0

        for left in range(len(nums)):
            prod = 1
            gcd = 0
            lcm = 1

            for right in range(left, len(nums)):
                num = nums[right]

                prod *= num
                gcd = math.gcd(gcd, num)
                lcm = math.lcm(lcm, num)

                if prod == gcd * lcm:
                    maxCount = max(maxCount, right - left + 1)

        return maxCount
