class Solution:
    def compress(self, chars: list[str]) -> int:
        p1=0
        p2=0
        n=len(chars)
        if n<2:
            return n
        while p1<n:
            count=1
            while p1<n-1 and chars[p1]==chars[p1+1]:
                count+=1
                p1+=1
            chars[p2]=chars[p1]
            p2+=1
            if count>1:
                for i in str(count):
                    chars[p2]=i
                    p2+=1
            p1+=1
        return p2



    