class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        count=Counter(arr)
        x=set()
        for i in count:
            if count[i] in x:
                return False
            else:
                x.add(count[i])
        return True
        