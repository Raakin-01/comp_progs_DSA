class Solution:
    def second(self,arr):
        unq_arr=sorted(set(arr))
        if len(unq_arr)<2:
            return-1,-1

        Second_smallest=unq_arr[1]
        Second_largest=unq_arr[-2]
        print("this is the 2nd largest ",Second_largest)
        print("this is the 2nd smallest",Second_smallest)
if __name__=="__main__":
    sol=Solution()
    arr=(-1,-3,10,20,30,40,50)
    sol.second(arr)
