class Solution {
public:
    string s;
    int dp[2001];
    bool palMemo[2001][2001];
    bool pal(int i, int j) {
        if (palMemo[i][j]) return true;
        while (i < j) {
            if (s[i] != s[j]) return false;
            ++i;
            --j;
        }
        return palMemo[i][j] = true;
    }
    int helper(int i) {
        if (i==s.length()) return -1;
        if (dp[i]!=-1) return dp[i];
        int ans=INT_MAX;
        for (int j = s.length() - 1; j >= i; j--){
            if (pal(i, j)){
                ans = min(ans, helper(j + 1) + 1);
            }
        }
        return dp[i] = ans;
    }

    int minCut(string str) {
        s = str;
        int n = s.length();
        for (int i = 0; i < n; i++){
             dp[i] = -1;
        }
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < n; j++) palMemo[i][j] = false;
        }
        return helper(0);
    }
};
