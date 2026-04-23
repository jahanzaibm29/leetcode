class Solution:
    def romanToInt(self, s: str) -> int:
        hashMap={}
        hashMap['I']=1
        hashMap['V']=5
        hashMap['X']=10
        hashMap['L']=50
        hashMap['C']=100
        hashMap['D']=500
        hashMap['M']=1000
        sum=0
        i=0
        while i<len(s):
            if i+1<len(s) and hashMap[s[i]]<hashMap[s[i+1]]:
                sum = sum + (hashMap[s[i+1]]-hashMap[s[i]])
                i=i+2
            else:
                sum += hashMap[s[i]]
                i +=1
        return sum


