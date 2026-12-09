from collections import defaultdict
class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        left=0
        right=len(sub)-1
        n=len(s)
        mappingDict = defaultdict(set)
        for key, val in mappings:
            mappingDict[key].add(val)
        while left<=n-len(sub):
            count=0
            for i in range(left,right+1,1):
                setVal = mappingDict[sub[i-left]]
                if s[i] == sub[i-left]:
                    count+=1
                elif s[i] in setVal:
                    count+=1
                else: break
            if count == len(sub):return True
            left+=1
            right+=1
        return False