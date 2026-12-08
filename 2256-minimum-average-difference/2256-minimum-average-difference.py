class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n=len(nums)
        mini=float('inf')
        res=0
        pre=[0]*n
        pre[0]=nums[0]
        for i in range(1,len(nums)):
            pre[i]=pre[i-1]+nums[i]
        #print("prefix:",pre)
        suf=[0]*n
        suf[n-1]=0
        for i in range(n-2,-1,-1):
            suf[i]=suf[i+1]+nums[i+1]
        #print("sufix:",suf)
        
        for i in range(n):
            p=pre[i]//(i+1)
            a=suf[i]//(n-i-1) if (n-i-1)>0 else 0
            d=abs(p-a)
            if d<mini:
                res=i
                mini=d

            
        return res
