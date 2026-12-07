class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        hCount = hamsters.count('H')
        buckets=0
        n=len(hamsters)
        i=0
        last=-2
        while i < n:
            print(i)
            if hamsters[i] == 'H':
                if last == i-1:
                    i+=1
                    continue
                if i<n-1 and hamsters[i+1] == '.':
                    buckets+=1
                    last=i+1
                    i+=1
                elif i>0 and hamsters[i-1] == '.':
                    buckets+=1
                    last=i-1
                    i+=1
                else: return -1
            else:
                i+=1
        return buckets
