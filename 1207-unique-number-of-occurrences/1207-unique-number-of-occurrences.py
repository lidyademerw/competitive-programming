class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        count=Counter(arr)
        val=list(count.values()) 
        if len(set(val))==len(val):
            return True
        else:
            return False
        

        