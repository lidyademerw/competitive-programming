class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        count=Counter(nums)
        i=0
        for x in [0,1,2]:
            for _ in range(count[x]):
                nums[i]=x
                i+=1


        

              
            

        