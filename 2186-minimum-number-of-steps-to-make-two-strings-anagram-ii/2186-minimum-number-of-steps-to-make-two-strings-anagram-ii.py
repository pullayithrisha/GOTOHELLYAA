class Solution:
    def minSteps(self, s: str, t: str) -> int:
        hm1=dict(Counter(s))
        hm2=dict(Counter(t))
        print("hm1:",s,"hm2:",hm2)
        res=0
        if hm1==hm2:
            return 0
        for k,c in hm1.items():
            if k in hm2:
                if hm1[k]<hm2[k]:
                    res+=(hm2[k]-hm1[k])
            else:
                res+=hm1[k]
        for k,c in hm2.items():
            if k in hm1:
                if hm2[k]<hm1[k]:
                    res+=(hm1[k]-hm2[k])
            else:
                res+=hm2[k]
        return res