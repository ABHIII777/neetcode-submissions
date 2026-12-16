class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left = 0
        right = len(heights) - 1
        best = 0

        while left < right:
            cur = (right - left) * min(heights[right], heights[left])
            best = max(best, cur)

            if heights[right] < heights[left]:
                right -= 1
            else:
                left += 1
        return best
