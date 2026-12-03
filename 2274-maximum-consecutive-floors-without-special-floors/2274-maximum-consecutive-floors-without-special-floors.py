class Solution:
    def maxConsecutive(self, b: int, t: int, special: list[int]) -> int:
        res=0
        special.sort()
        f=special[0]-b
        l=t-special[len(special)-1]
        print("f:",f, "l:",l)
        res=max(f,l)
        for i in range(1,len(special)):
            c=special[i]-special[i-1]-1
            res=max(res,c)
        return res
