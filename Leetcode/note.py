class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        ctr=0
        for i in range(len(nums)):
            for j in range(len(nums)):
                if nums[i]==nums[j]:
                    nums[j]=0
                    nums[i],nums[j]=nums[j],nums[i]
                    ctr+=1
