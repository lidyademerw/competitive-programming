class Solution:
    def findDifference(self, nums1: List[int], nums2: List[int]) -> List[List[int]]:
        x1= set(nums1)
        x2=set(nums2)
        res=[[],[]]
        for i in x1:
            if i not in x2:
                res[0].append(i)
        for i in x2:
            if i not in x1:
                res[1].append(i)
        return res
       
        