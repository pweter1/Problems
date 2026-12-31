class Solution:
    def maxArea(self, heights: List[int]) -> int:
        maximum = 0

        for i in range(len(heights) - 1):
            for j in range(i + 1, len(heights)):
                amount = (j - i) * min(heights[i], heights[j])

                maximum = max(maximum, amount)
        return maximum
