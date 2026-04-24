class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        fix=strs[0]
        for str in strs:
            while not fix.startswith(str):
                str = str[:-1]
            fix = str
        return fix