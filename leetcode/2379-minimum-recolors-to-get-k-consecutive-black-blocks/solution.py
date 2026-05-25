class Solution:
    def minimumRecolors(self, blocks: str, k: int) -> int:
        mi=len(blocks)
        for i in range(0,len(blocks)-k+1):
            x=blocks[i:i+k].count("W")
            if x<mi:
                mi=x
                if mi==0:
                    return mi
        return mi