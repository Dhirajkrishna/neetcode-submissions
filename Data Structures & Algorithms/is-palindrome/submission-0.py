class Solution:
    def isPalindrome(self, s: str) -> bool:
        sr=""
        for i in  s:
            if i.isalnum():
                sr=sr+i.lower()
        rev=sr[::-1]
        if rev==sr:
            return True
        else:
            return False
        