class Solution:

    def encode(self, strs: List[str]) -> str:
        fullStr = ""
        for s in strs:
            fullStr+= f"{len(s)}#{s}"


        return fullStr

    def decode(self, s: str) -> List[str]:
        result=[]
        i=0
        while i<len(s):
            curr = s.index('#',i)
            num = int(s[i:curr])
            result.append(s[curr+1: curr+1+num])
            i=curr+1+num
            
        return result
