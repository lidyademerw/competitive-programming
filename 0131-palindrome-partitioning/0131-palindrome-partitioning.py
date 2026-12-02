class Solution:
    def partition(self, s: str) -> list[list[str]]:
        res=[]
        def backtrack(start,path):
            if start==len(s):
                res.append(path[:])
                return
            for i in range(start,len(s)):
                partition=s[start:i+1]
                if partition==partition[::-1]:
                    path.append(partition)
                    backtrack(i+1,path)
                    path.pop()
        backtrack(0,[])
        return res
        

        