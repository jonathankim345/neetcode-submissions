class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        left = 0 
        right = n - 1
        maxLeft, maxRight = height[left], height[right]
        res = 0 
        while left < right: 
            maxRight = max(maxRight, height[right])
            # This is the case where 
            if maxLeft <= maxRight:
                res += maxLeft - height[left]
                left += 1
                maxLeft = max(maxLeft, height[left])
            else:
                res += maxRight - height[right]
                right -= 1
                maxRight = max(maxRight, height[right])
        return res
        