class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        cnt=0
        temp=cnt
        for i in nums:
            if i==1:
                cnt=cnt+1
                if temp<cnt:
                    temp=cnt
            else:
                cnt=0
        return temp
