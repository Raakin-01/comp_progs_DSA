class Solution:
    def unionArray(self, nums1, nums2):
       i=0
       j=0
       result=[]
       n=len(nums1)
       m=len(nums2)
       while i<n and j<m:
           if nums1[i]<nums2[j]:
               result.append(nums1[i])
               i+=1

           elif nums1[i]>nums2[j]:
               result.append(nums2[j])
               j+=1
           else:
               result.append(nums1[i])
               i+=1
               j+=1
