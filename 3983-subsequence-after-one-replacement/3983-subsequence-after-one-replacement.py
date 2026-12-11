class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        i0 = 0
        i1 = 0
        m = len(s)

        for ch in t:
            if i1 < m and s[i1] == ch:
                i1 += 1

            i1 = min(m, max(i1, i0 + 1))

            if i0 < m and s[i0] == ch:
                i0 += 1

        return i1 == m