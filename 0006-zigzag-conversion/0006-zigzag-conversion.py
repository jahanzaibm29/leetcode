class Solution:
    def convert(self, s: str, numRows: int) -> str:
        mymap={}
        pointer=1
        ptrdir='f'
        for i in range(len(s)):
            mymap.setdefault(pointer,[]).append(s[i])
            if ptrdir == 'f':
                pointer+=1
            elif ptrdir == 'r':
                pointer-=1
            if pointer == numRows:
                ptrdir='r'
            if pointer == 1:
                ptrdir= 'f'
        res=""
        for row in mymap:
            res +="".join(mymap[row])
        return res