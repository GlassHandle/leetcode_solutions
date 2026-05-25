class Solution {
public:
    vector<int> spiralOrder(vector<vector<int>>&matrix) {
    vector<int> result;
        if(matrix.empty()) return result;

        int row_st = 0;
        int row_end = matrix.size() - 1;
        int col_st = 0;
        int col_end = matrix[0].size() - 1;

        while(row_st <= row_end && col_st <= col_end) {
            for(int col = col_st; col <= col_end; col++) {
                result.push_back(matrix[row_st][col]);
            }
            row_st++;
            for(int row = row_st; row <= row_end; row++) {
                result.push_back(matrix[row][col_end]);
            }
            col_end--;

            if(row_st <= row_end) {
                for(int col = col_end; col >= col_st; col--) {
                    result.push_back(matrix[row_end][col]);
                }
                row_end--;
            }

            if(col_st <= col_end) {
                for(int row = row_end; row >= row_st; row--) {
                    result.push_back(matrix[row][col_st]);
                }
                col_st++;
            }
        }

        return result;
}};