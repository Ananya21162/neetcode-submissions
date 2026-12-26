class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        maxArea = 0
        stack = []
        for i in range(len(heights)):
            curr = heights[i]
            start = i
            while len(stack) > 0 and curr < stack[-1][1]:
                # update max area & pop
                maxArea = max(maxArea, stack[-1][1]* (i-stack[-1][0]))
                idx, height = stack.pop()
                start = idx
            
            stack.append([start,curr])
        for i in range(len(stack)):
            # print(maxArea,stack)
            maxArea = max(maxArea, (stack[i][1]* (len(heights)-stack[i][0])))

        return maxArea


