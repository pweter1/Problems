class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        map = {')':'(', '}': '{', ']': '['}

        for i, n in enumerate(s):
            if n in map.values():
                stack.append(n)
            else:
                if map[n] != stack[-1]:
                    return False
                else:
                    stack.pop()
                
        return len(stack) == 0
