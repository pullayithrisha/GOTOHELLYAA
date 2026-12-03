class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        s=set(nums)
        if len(s)==1 or len(nums)==1:
            return 1
        if len(nums)==0:
            return 0
        res=0
        for i in s:
            #print("i:",i)
            if i-1 not in s:
                start=1
                j=i
                #print("start:",start)
                while j+1 in s:
                    start+=1
                    j+=1
                #print("startmax:",start)
                res=max(res,start)
        return res
        