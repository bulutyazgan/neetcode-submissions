class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums) - 1
        while l < r:
            m = l + (r - l) // 2
            if nums[m] > nums[r]:
                l = m + 1
            else:
                r = m
        pivot = r
        if pivot == 0:
            return self.binary_search(nums, 0, len(nums) - 1, target)
        elif target >= nums[0]:
            return self.binary_search(nums, 0, pivot - 1, target)
        else:
            return self.binary_search(nums, pivot, len(nums) - 1, target)

    def binary_search(self, nums, l, r, target):
        while l <= r:
            m = l + (r - l) // 2
            if nums[m] > target:
                r = m - 1
            elif nums[m] < target:
                l = m + 1
            else:
                return m
        return -1
            