class Solution:
    def fib(self, n: int) -> int:
        def fab(n):
            if n==1 or n==0:
                return n
            return fab(n-1)+fab(n-2)
        return fab(n)
