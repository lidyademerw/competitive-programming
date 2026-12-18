class Solution:
    def countSmaller(self, nums: list[int]) -> list[int]:
        n=len(nums)
        ans=[0]*n
        arr=[(val,indx) for indx ,val in enumerate(nums)]
        def merge(arr):
            if len(arr)<=1:
                return arr
            mid=len(arr)//2
            left=merge(arr[:mid])
            right=merge(arr[mid:])
            lst=[]
            i=0
            j=0
            while i<len(left) and j<len(right):
                if left[i][0]<=right[j][0]:
                    val,indx=left[i]
                    ans[indx]+=j
                    lst.append(left[i])
                    i+=1
                else:
                    lst.append(right[j])
                    j+=1
            while i < len(left):
                val,indx=left[i]
                ans[indx]+=j
                lst.append(left[i])
                i+=1
            while j<len(right):
                lst.append(right[j])
                j+=1
            return lst
        merge(arr)
        return ans


       


            


        