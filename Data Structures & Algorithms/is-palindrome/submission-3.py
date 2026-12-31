class Solution:
    def isPalindrome(self, s: str) -> bool:
        lower = s.lower()
        new = []

        for c in range(len(lower)):
            if lower[c].isalnum():
                new.append(lower[c])

            
        i = 0
        j = len(new) - 1
        while i < len(new):
            if new[i] != new[j]:
                return False
            i += 1
            j -= 1
        return True
