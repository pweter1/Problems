class Solution:
    def isPalindrome(self, s: str) -> bool:
        lower = s.lower()
        new = []

        for c in range(len(lower)):
            if lower[c].isalnum():
                new.append(lower[c])
            
        for i in range(len(new) // 2):
            j = len(new) - 1 - i
            if new[i] != new[j]:
                return False
        return True
