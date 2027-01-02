class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        ctr=0
        can=nums[0]
        n=len(nums)

        temp=0
        i=0

        while i<n:
            if ctr==0:
                can=nums[i]
            if can==nums[i]:
                ctr+=1
            else:
                ctr-=1

            i+=1
        return can
