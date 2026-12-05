class Solution:
    def resultingString(self, s: str) -> str:
        def isConsective(char1,char2):
            pos1 = ord(char1)-ord('a')
            pos2 = ord(char2)-ord('a')
            return (pos2-pos1) % 26 in (1,25)
        res=[]
        for char in s:
            if res and isConsective(res[-1],char):
                res.pop()
            else:
                res.append(char)
        return "".join(res)