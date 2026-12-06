class Solution:
    def closeStrings(self, w1: str, w2: str) -> bool:
        hm1=dict(Counter(w1))
        hm2=dict(Counter(w2))
        return hm1.keys()==hm2.keys() and sorted(hm1.values())==sorted(hm2.values())