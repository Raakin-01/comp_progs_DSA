class Solution:
    def intersectionArray(self, nums1, nums2):
        m=len(nums1)
        n=len(nums2)
        result=[]
        i=0
        j=0
        while i <m and j<n:
            if nums1[i]==nums2[j]:
                result.append(nums1[i])
                i+=1
                j+=1
            elif nums1[i]>nums2[j]:
                j+=1
            else:
                i+=1
        return result
