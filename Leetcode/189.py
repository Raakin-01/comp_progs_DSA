class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        result = [0] * len(nums)
        for i in range(len(nums)):
            new_index = (i + k) % len(nums)
            result[new_index]=nums[i]

        nums[:] = result
