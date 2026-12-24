class Solution:
    def largest(self,arr):
        if not arr:
            return None

        large=arr[0]
        for nums in arr:
            if nums>large:
                large=nums
        print("biggest element is", large)

if __name__=="__main__":
    sol=Solution()
    arr=[50,40,30,20,10]
    sol.largest(arr)
