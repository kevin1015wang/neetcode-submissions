class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        # define sliding window
        left = 0
        right = len(s1) - 1

        # define map_s1
        map_s1 = {}

        for letter in s1:
            if letter in map_s1:
                map_s1[letter] += 1
            else:
                map_s1[letter] = 1

        # determine if window is permutation
        while right < len(s2):
            map_s2 = {}

            for index in range(left, right + 1):
                if s2[index] in map_s2:
                    map_s2[s2[index]] += 1
                else:
                    map_s2[s2[index]] = 1
            
            if map_s2 == map_s1:
                return True
            
            left += 1
            right += 1
        
        return False
            
            
        