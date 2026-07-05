class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        text1=[]
        text2=[]
        for txt in s:
            if txt is '#':
                if text1:
                    text1.pop()
            else:
                text1.append(txt)
        for txt in t:
            if txt is '#':
                if text2:
                    text2.pop()
            else:
                text2.append(txt)
        while text1 and text2:
            if text1.pop() != text2.pop():
                return False
        if text1 or text2:
            print(text1)
            print(text2)
            return False
        else:
            return True 