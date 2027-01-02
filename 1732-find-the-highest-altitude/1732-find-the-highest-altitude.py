class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        prefix=[0]
        for i in gain:
            prefix.append(prefix[-1]+i)
        return max(prefix)
        