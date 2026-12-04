class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        i=0
        j=len(s)-1
        while i<=j and i<len(s) and j>-1:
            if s[i]==s[len(s)-i-1]:
                return i
            i+=1
            j-=1
        return -1