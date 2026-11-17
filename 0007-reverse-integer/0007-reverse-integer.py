class Solution:
    def reverse(self, x: int) -> int:
        s = str(x)
        result=''
        for i in range(len(s)):
            result += s[-(i+1)]
        if result[-1] == "-":
            result = -int(result[0:-1])
        result = int(result)
        if result > 2**31-1 or result < -2**31:
            return 0
        return result
        