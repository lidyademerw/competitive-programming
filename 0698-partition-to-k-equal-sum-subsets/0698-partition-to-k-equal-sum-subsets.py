class Solution:
    def canPartitionKSubsets(self, nums: list[int], k: int) -> bool:
        total = sum(nums)
        if total % k != 0:
            return False
        target = total // k
        nums.sort(reverse=True)
        if nums[0] > target:
            return False
        used = [False] * len(nums)
        def backtrack(start, k, res):
            if k == 1:
                return True
            if res == target:
                return backtrack(0, k - 1, 0)
            for i in range(start, len(nums)):
                if used[i]:
                    continue
                if res + nums[i] > target:
                    continue
                used[i] = True
                if backtrack(i + 1, k, res + nums[i]):
                    return True
                used[i] = False
                if res == 0:
                    return False
            return False

        return backtrack(0, k, 0)