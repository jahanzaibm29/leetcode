class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        seen = set()

        for mask in range(16):
            bits = bin(mask).count('1')

            if bits > presses or (presses - bits) % 2 != 0:
                continue

            bulbs = []

            for i in range(min(n, 6)):
                bulb = 1

                if mask & 1:  # Flip all bulbs
                    bulb ^= 1
                if mask & 2 and (i + 1) % 2 == 0:  # Even positions
                    bulb ^= 1
                if mask & 4 and (i + 1) % 2 == 1:  # Odd positions
                    bulb ^= 1
                if mask & 8 and (i + 1) % 3 == 1:  # Every 3rd starting at 1
                    bulb ^= 1

                bulbs.append(bulb)

            seen.add(tuple(bulbs))

        return len(seen)