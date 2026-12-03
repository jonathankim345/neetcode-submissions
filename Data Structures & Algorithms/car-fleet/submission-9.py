class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        n = len(position)
        cars = []
        for i in range(n):
            cars.append((position[i], speed[i]))
        cars.sort(reverse=True)
        stack = []
        for c in cars: 
            if stack and (target - stack[-1][0])/stack[-1][1] >= (target - c[0])/c[1]:
                continue
            else: 
                stack.append(c)
        return len(stack)