class Solution:
    def minSteps(self, s: str, t: str) -> int:
        hm1=dict(Counter(s))
        hm2=dict(Counter(t))
        res=0
        #print("hm1:",hm1,"hm2:",hm2)
        for k,c in hm2.items():
            if k in hm1:
                if hm1[k]<hm2[k]:
                    res+=(hm2[k]-hm1[k])
            else:
                res+=hm2[k]
        #print("res:",res) 
        return res