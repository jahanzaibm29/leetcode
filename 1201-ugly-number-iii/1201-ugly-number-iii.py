
from math import lcm

class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:

        def countUgly(x):
            ab = lcm(a, b)
            ac = lcm(a, c)
            bc = lcm(b, c)
            abc = lcm(ab, c)

            return (
                x // a + x // b + x // c 
                - x // ab - x // ac - x // bc
                + x // abc
            )

        left = 1
        right = min(a, b, c) * n

        while left < right:
            mid = (left + right) // 2
            print("upper bound : ",mid)
            print("multiple included : ",countUgly(mid))
            if countUgly(mid) >= n:
                right = mid
            else:
                left = mid + 1

        return left
