class Solution:
    def isPalindrome(self, x: int) -> bool:
        # return str(x) == str(x)[::-1]
        original = x
        rev = 0
 
        while x > 0:
            digit = x % 10
            rev = rev * 10 + digit
            x //= 10
        return original == rev