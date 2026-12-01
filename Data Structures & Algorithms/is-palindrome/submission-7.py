class Solution:
    def isPalindrome(self, s: str) -> bool:
        i, j = 0, len(s) - 1

        s_lower = s.lower()

        while i < j:
            while i <= j and not s[i].isalnum():
                i += 1
            while i <= j and not s[j].isalnum():
                j -= 1

            if i > j:
                break
            
            if s_lower[i] != s_lower[j]:
                return False
            
            i += 1
            j -= 1
        
        return True
            
            