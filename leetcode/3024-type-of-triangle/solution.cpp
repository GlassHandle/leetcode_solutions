class Solution {
public:
    string triangleType(vector<int>& nums) {
        sort(nums.begin(),nums.end());
        if (nums[0]+nums[1]<=nums[2]){
            return "none";
        }
        set<int> s = {nums[0], nums[1], nums[2]};
        int un = s.size();
        return (un == 1) ? "equilateral" :
            (un == 3) ? "scalene" : "isosceles";
    }
};