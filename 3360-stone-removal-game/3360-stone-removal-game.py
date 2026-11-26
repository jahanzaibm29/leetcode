class Solution:
    def canAliceWin(self, n: int) -> bool:
        aliceTurn=True
        count=10
        while n>=0:
            if not aliceTurn and count > n:
                return True
            elif aliceTurn and count>n: return False
            n = n-count
            count-=1
            aliceTurn = not aliceTurn
        return aliceTurn        
