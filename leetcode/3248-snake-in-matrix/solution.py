class Solution(object):
    def finalPositionOfSnake(self, n, commands):
        b=0
        for i in commands:
            if i=='RIGHT':
                b+=1
            elif i=='LEFT':
                b-=1
            elif i=='DOWN':
                b+=n
            else:
                b-=n
        return b