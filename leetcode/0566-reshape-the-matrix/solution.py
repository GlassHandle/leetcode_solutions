class Solution:
    def matrixReshape(self, mat: List[List[int]], r: int, c: int) -> List[List[int]]:
        if r*c!=len(mat)*len(mat[0]):
            return mat
        b=[]
        for i in range(0,len(mat)):
            for j in range(0,len(mat[0])):
                b.append(mat[i][j])
        mat=[]
        for i in range(0,len(b),c):
            mat.append(b[i:i+c])
        return mat