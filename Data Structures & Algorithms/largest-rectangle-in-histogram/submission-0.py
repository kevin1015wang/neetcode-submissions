class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        max_area = 0
        stack = []

        start = 0

        for index, height in enumerate(heights):
            start = index
            while stack and stack[-1][1] > height:
                popped_element = stack.pop()
                start = popped_element[0]
                curr_area = (index - start) * popped_element[1]

                if curr_area > max_area:
                    max_area = curr_area
            
            stack.append([start, height])

        # final loop check
        for index, height in stack:
            final_area = height * (len(heights) - index)
            if final_area > max_area:
                max_area = final_area 

        return max_area