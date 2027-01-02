class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        leftsum=[0]
        rightsum=[0]
        for i in nums:
            leftsum.append(leftsum[-1]+i)
        for j in reversed(nums):
            rightsum.append(rightsum[-1]+j)
        for i in range(len(nums)):
            if leftsum[i]==rightsum[len(nums)-i-1]:
                return i
        return -1

        