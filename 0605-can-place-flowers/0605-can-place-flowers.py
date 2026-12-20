class Solution:
    def canPlaceFlowers(self, flowerbed: list[int], n: int) -> bool:
        if len(flowerbed)<0:
            return True
        for i in range(len(flowerbed)):
             if (i==0 or flowerbed[i-1]==0 ) and flowerbed[i]==0 and ( i==len(flowerbed)-1 or flowerbed[i+1]==0):
                flowerbed[i]=1
                n-=1
        return n<=0
        