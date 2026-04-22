class Solution:
    def isPalindrome(self, x: int) -> bool:
        

        # for even integer
        arr = str(x)
        right = 0
        left = len(arr)-1
        while right<left:
            if arr[right] == arr[left]:
                right += 1
                left -= 1
            else:
                return False
        
        return True


        # for index,digit in enumerate(digit_list):
        #     print(digit)