class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        leftMax = [height[0]]
        for h in height[1:]: 
            if h > leftMax[-1]:
                leftMax.append(h)
            else:
                leftMax.append(leftMax[-1])
        rightMax = [0] * n
        rightMax[-1] = height[-1]
        for j in range(n - 2, -1, -1):
            if height[j] > rightMax[j + 1]:
                rightMax[j] = height[j]
            else:
                rightMax[j] = rightMax[j + 1]
        result = 0
        for i in range(n):
            result += (min(leftMax[i], rightMax[i]) - height[i])
        return result
        