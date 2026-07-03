class Solution:
    def isValid(self, s: str) -> bool:
        stack=[]
        map={')':'(',']':'[',"}":'{'}
        for ch in s:
            if not stack and ch in map:
                return False
            if stack and ch in map and map[ch] == stack[-1]:
                stack.pop()
            else:
                stack.append(ch)
        print(len(stack))
        return len(stack) == 0