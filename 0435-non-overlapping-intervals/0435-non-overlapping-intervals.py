class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
        intervals.sort()
        res=0
        prev=0
        for i in range(1,len(intervals)):
            if intervals[i][0]<intervals[prev][1]:
                res+=1
                if intervals[i][1] < intervals[prev][1]:
                    prev=i 
            else:
                prev=i
        return res
        