class Solution:
    def maxArea(self, heights: List[int]) -> int:

        l, r = 0, len(heights) - 1
        maximum = 0
        while l < r:
            amount = (r - l) * min(heights[l], heights[r])
            maximum = max(maximum, amount)

            if heights[l] <= heights[r]:
                l += 1

            elif heights[l] >= heights[r]:
                r -= 1
        return maximum