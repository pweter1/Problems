class Solution:
    def maxArea(self, heights: List[int]) -> int:
        maximum = 0

        for i in range(len(height) - 1):
            for j in range(i + 1, len(height)):
                amount = (j - i) * min(height[i], height[j])

                maximum = max(maximum, amount)

        return maximum
