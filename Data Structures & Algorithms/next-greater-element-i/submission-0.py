class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        nge_map = {}
        stack = []

        for num in nums2:
            while stack and stack[-1] < num:
                nge_map[stack.pop()] = num
            stack.append(num)

        for num in stack:
            nge_map[num] = -1

        return [nge_map[num] for num in nums1]