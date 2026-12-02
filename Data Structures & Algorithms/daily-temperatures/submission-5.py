class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        # Want to store indices in the stack
        # You can keep popping from the stack
        # the stack is keeping the temperatures
        stack = []
        res = [0] * len(temperatures)
        for i, t in enumerate(temperatures):
            while stack and temperatures[stack[-1]] < t:
                index = stack.pop()
                res[index] = i - index
            stack.append(i)
        return res
