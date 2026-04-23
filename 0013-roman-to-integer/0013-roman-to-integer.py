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
            if i+1<len(s) and s[i] =='I'and s[i+1] == 'V':
                sum += 4
                i=i+2
            elif i+1<len(s) and s[i] =='I'and s[i+1] == 'X':
                sum += 9
                i=i+2
            elif i+1<len(s) and s[i] =='X'and s[i+1] == 'L':
                sum += 40
                i=i+2
            elif i+1<len(s) and s[i] =='X'and s[i+1] == 'C':
                sum += 90
                i=i+2
            elif i+1<len(s) and s[i] =='C'and s[i+1] == 'D':
                sum += 400
                i=i+2
            elif i+1<len(s) and s[i] =='C'and s[i+1] == 'M':
                sum += 900
                i=i+2
            else:
                sum += hashMap[s[i]]
                i +=1
        return sum


