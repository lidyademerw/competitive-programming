class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        right=[1]
        for i in range(len(nums)-1,0,-1):
            right.append(right[-1]*nums[i])
        right=right[::-1]
        left=1
        for i in range(len(nums)):
            right[i]=right[i]*left
            left*=nums[i]
        return right
        