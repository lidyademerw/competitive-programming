class Solution:
    def restoreIpAddresses(self, s: str) -> list[str]:
        res=[]
        def backtrack(start,path):
            if len(path)==4:
                if start==len(s):
                    res.append(".".join(path))
                return
            for i in range(start,min(start+3,len(s))):
                partion=s[start:i+1]
                if len( partion)>1 and partion[0]=="0" or int(partion)>255:
                    continue
                path.append(partion)
                backtrack(i+1,path)
                path.pop()
        backtrack(0,[])
        return res
        