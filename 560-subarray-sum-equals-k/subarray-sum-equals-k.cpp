class Solution {
public:
    int subarraySum(vector<int>& nums, int k) {
        unordered_map<int, int> mp = { {0, 1}};

        int pre = 0;
        int numk = 0;

        for (int i = 0; i < nums.size(); i++) {
            
            pre += nums[i];

            if (mp.contains(pre - k)) numk += mp[pre - k];
            mp[pre]++;

        }
        return numk;
    }
};