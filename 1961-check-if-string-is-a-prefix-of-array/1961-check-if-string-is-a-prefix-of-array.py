class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        res=''
        for item in words:
            res += item
            if res == s:
                return True
        return False