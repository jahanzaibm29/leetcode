class Solution:
    def appealSum(self, s: str) -> int:
        n = len(s)
        last_seen = {}
        ans = 0

        for i, char in enumerate(s):
            prev = last_seen.get(char, -1)

            ans += (i - prev) * (n - i)

            last_seen[char] = i

        return ans