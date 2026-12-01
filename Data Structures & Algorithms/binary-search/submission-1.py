class Solution:
    def search(self, nums: List[int], target: int) -> int:
        def binary_search(nums, low, high, target):
            if low > high:
                return -1
            mid = low + (high - low) // 2
            if target < nums[mid]:
                return binary_search(nums, low, mid - 1, target)
            elif target > nums[mid]:
                return binary_search(nums, mid + 1, high, target)
            elif nums[mid] == target:
                return mid
        return binary_search(nums, 0, len(nums) - 1, target)
    