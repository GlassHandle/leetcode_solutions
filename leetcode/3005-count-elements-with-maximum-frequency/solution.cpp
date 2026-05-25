class Solution {
public:
    int maxFrequencyElements(vector<int>& nums) {
        unordered_map<int, int> m;
        int mx = 0, v = 0;
        for (int x : nums) {
            m[x]++;
            mx = max(mx, m[x]);
        }
        for (auto [a, b] : m) {
            if (b == mx) v += b;
        }
        return v;
    }
};