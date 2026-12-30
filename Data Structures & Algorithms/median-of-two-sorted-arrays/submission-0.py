class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        taken_shorter = 0
        taken_longer = 0

        # find number taken from shorter list
        if len(nums1) <= len(nums2):
            shorter, longer = nums1, nums2
        else:
            shorter, longer = nums2, nums1
        
        total = len(shorter) + len(longer)
        left_size = (total + 1) // 2

        low, high = 0, len(shorter)
        while low <= high:
            taken_shorter = (low + high) // 2
            taken_longer = left_size - taken_shorter
        
            # use counts to inspect values right next to cut
            shorter_left = shorter[taken_shorter - 1] if taken_shorter > 0 else float("-inf")
            shorter_right = shorter[taken_shorter] if taken_shorter < len(shorter) else float("inf")

            longer_left = longer[taken_longer - 1] if taken_longer > 0 else float("-inf")
            longer_right = longer[taken_longer] if taken_longer < len(longer) else float("inf")

            if shorter_left <= longer_right and longer_left <= shorter_right:
                if total % 2 == 1:
                    return float(max(shorter_left, longer_left))
                return (max(shorter_left, longer_left) + min(shorter_right, longer_right)) / 2
            elif shorter_left > longer_right:
                high = taken_shorter - 1
            else:
                low = taken_shorter + 1



        
        
