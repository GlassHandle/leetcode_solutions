class Solution {
public:
    vector<vector<string>> groupAnagrams(vector<string>& strs) {
        map<string,vector<string>>temp;
        for (auto i:strs){
            string s=i;
            sort(s.begin(),s.end());
            temp[s].push_back(i);
        }
        vector<vector<string>> ans;
        for (auto i:temp)
        ans.push_back(i.second);
        return ans;
    }
};