class Solution:
    def flipAndInvertImage(self, image: List[List[int]]) -> List[List[int]]:
        b=len(image)
        for i in range(0,b):
            l=image[i][:]
            for j in range(0,b):
                image[i][j]=1 if l[b-1-j]==0 else 0
        return image