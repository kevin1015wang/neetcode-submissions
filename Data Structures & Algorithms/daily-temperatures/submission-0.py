class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        result = [0] * len(temperatures)

        stack = []

        for index, temperature in enumerate(temperatures):
            while stack and temperature > stack[-1][0]:
                # pop that day and calc the result
                old_temperature, old_index = stack.pop()
                result[old_index] = index - old_index
            else:
                stack.append([temperature, index])
        
        return result
            