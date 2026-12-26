class Solution:
    def predictPartyVictory(self, senate: str) -> str:
        senate=list(senate)
        r=deque()
        d=deque()

        for i,c in enumerate(senate):
            if c=="R":
                r.append(i)
            else:
                d.append(i)
        while r and d:
            rturn=r.popleft()
            dturn=d.popleft()
            if rturn < dturn:
                r.append(rturn+len(senate))
            else:
                d.append(dturn+len(senate))

        return "Radiant" if r else  "Dire"



        