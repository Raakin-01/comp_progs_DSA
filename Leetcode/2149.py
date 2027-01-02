class Solution:
    def rearrangeArray(self, nums: list[int]) -> list[int]:
        temp1=[]
        temp2=[]
        result=[]
        i=0
        n=len(nums)
        new=nums
        while i<n:
            if new[i]>0:
                temp1.append(new[i])
            else:
                temp2.append(new[i])
            i+=1
        for i in range(n):
            if i%2==0 :
                result.append(temp1[i//2])
            else:
                result.append(temp2[i])
        return result
