from typing import List

class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        
        stack = []
        cars = []
        for p, s in zip(position, speed):
            cars.append((p, s))
        
        cars = sorted(cars, reverse=True)
        print(cars)
        for p, s in cars:
            time = (target-p) / s
            if not stack or time > stack[-1]:
                stack.append(time)
                print(time)
        return len(stack)
            
    
sol = Solution()
target = 12
position = [10,8,0,5,3]
speed = [2,4,1,1,3]

print(sol.carFleet(target, position, speed))