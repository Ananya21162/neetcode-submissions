class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        sorted_pos, sorted_speed = zip(*sorted(zip(position, speed), key=lambda x: x, reverse=True))
                # Convert tuples back to lists
        sorted_pos = list(sorted_pos)     #
        sorted_speed = list(sorted_speed) # ['apple', 'cherry', 'banana']
        time = []
        for i in range(len(position)):
            sorted_pos[i] = target-sorted_pos[i]

            time.append(sorted_pos[i]/sorted_speed[i])
        stack = []
        for i in range(len(time)):
            stack.append(time[i])
            if len(stack) >=2 and stack[-1] <= stack[-2]:
                stack.pop()
        return len(stack)

        
     