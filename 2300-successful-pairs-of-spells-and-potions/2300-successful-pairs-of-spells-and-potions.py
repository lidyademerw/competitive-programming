class Solution:
    def successfulPairs(self, spells: list[int], potions: list[int], success: int) -> list[int]:
        potions.sort()
        res=[]
        for i in spells:
            high=len(potions)-1
            low=0
            while low<=high:
                mid=(high+low)//2
                if i*potions[mid]>=success:
                    high=mid-1
                else:
                    low=mid+1
            res.append(len(potions)-low)
        return res
            


        