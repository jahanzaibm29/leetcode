class Solution:
    def replaceDigits(self, s: str) -> str:
        res=[]
        for i in range(0,len(s),2):
            res.append(s[i])
            if i+1 <len(s):
                res.append(chr((((ord(s[i])-ord('a'))%26)+int(s[i+1])) + ord('a')))
        return "".join(res)