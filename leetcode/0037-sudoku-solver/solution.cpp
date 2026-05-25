class Solution {
public:
    vector<vector<char>> solveSudoku(vector<vector<char>>& board){
        place(board,0,0);
        return board;
    }

    bool place(vector<vector<char>>& board, int i, int j){
        if(i==9) return true;

        if(board[i][j]!='.'){
            if(j!=8) return place(board,i,j+1);
            else return place(board,i+1,0);
        }
        else {
            for(char c='1'; c<='9'; c++){
                if(safe(board,i,j,c)){
                    board[i][j] = c;
                    if(j!=8){
                        if(place(board,i,j+1)) return true;
                    } else {
                        if(place(board,i+1,0)) return true;
                    }
                    board[i][j] = '.';
                }
            }
        }
        return false;
    }

    bool safe(vector<vector<char>>& board, int i, int j, char c){
        for(int x=0; x<9; x++){
            if(board[i][x] == c || board[x][j] == c || 
               board[3*(i/3) + x/3][3*(j/3) + x%3] == c)
                return false;
        }
        return true;
    }
};
