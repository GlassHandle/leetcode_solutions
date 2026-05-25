using MemoKey = pair<int, int>;
class Solution {
private:
    map<MemoKey, int> memo;
    int rec(const string &w1, const string &w2, int i, int j){
        if(memo.count({i,j})){
            return memo[{i,j}];
        }

        if(i == w1.length()){
            return w2.length() - j;
        }

        if(j == w2.length()){
            return w1.length() - i;
        }

        int res;

        if(w1[i] == w2[j]){
            res = rec(w1,w2,i+1,j+1);
        }else{
            int s = rec(w1,w2,i+1,j+1);
            int k = rec(w1,w2,i,j+1);
            int d = rec(w1,w2,i+1,j);

            res = 1 + min({s, k, d});
        }

        memo[{i,j}]= res;
        return res;
    }
public:
    int minDistance(string w1, string w2) {
       memo.clear();
       return rec(w1, w2, 0, 0);
    }
};