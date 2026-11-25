
class Solution:
    def smallestUniqueSubarray(self, nums: List[int]) -> int:
        n = len(nums)

        mod1, mod2 = 10**9 + 7, 10**9 + 9
        base1, base2 = 911382323, 972663749

        h1 = [0] * (n + 1)
        h2 = [0] * (n + 1)
        p1 = [1] * (n + 1)
        p2 = [1] * (n + 1)

        for i in range(n):
            h1[i+1] = (h1[i] * base1 + nums[i]) % mod1
            h2[i+1] = (h2[i] * base2 + nums[i]) % mod2

            p1[i+1] = (p1[i] * base1) % mod1
            p2[i+1] = (p2[i] * base2) % mod2

        def check(length):
            freq = {}

            for left in range(n - length + 1):
                right = left + length

                hash1 = (h1[right] - h1[left] * p1[length]) % mod1
                hash2 = (h2[right] - h2[left] * p2[length]) % mod2

                key = (hash1, hash2)
                freq[key] = freq.get(key, 0) + 1

            return any(count == 1 for count in freq.values())

        low, high = 1, n

        while low < high:
            mid = (low + high) // 2

            if check(mid):
                high = mid
            else:
                low = mid + 1

        return low
