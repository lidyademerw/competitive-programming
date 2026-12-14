class Solution:
    def kClosest(self, points: list[list[int]], k: int) -> list[list[int]]:
        def quickselection(low,high):
            if low>=high:
                return
            pivot=random.randint(low,high)
            L=low
            r=high
            pivot_dis=pow(points[pivot][0],2) + pow(points[pivot][1],2)
            while L<=r:
                while L<=r and (pow(points[L][0],2) + pow(points[L][1],2))<pivot_dis:
                    L+=1
                while L<=r and (pow(points[r][0],2) + pow(points[r][1],2))>pivot_dis:
                    r-=1
                if L<=r:
                    points[L],points[r]=points[r],points[L]
                    L+=1
                    r-=1
            if k<=r:
                quickselection(low,r)
            if k>=L:
                 quickselection(L,high)
        quickselection(0,len(points)-1)
        return points[:k]
       

