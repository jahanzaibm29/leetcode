class Solution:
    def isPalindrome(self,s: str) -> bool:
        l = 0
        r = len(s) - 1
        while l < r:
            print("left : ", l)
            print("right : ", r)
            if not s[l].isalnum():
                print("left is not alpha : ", s[l])
                l += 1
                continue
            elif not s[r].isalnum():
                print("right is not alpha : ", s[r])
                r -= 1
                continue

            if s[l].lower() != s[r].lower():
                print("running this", s[l].lower(), s[r].lower())
                return False
            else:
                l += 1
                r -= 1
        return True
