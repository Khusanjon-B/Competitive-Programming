class Solution {
public:
    vector<int> productExceptSelf(vector<int>& nums) {
        vector<int> ans;

        vector<int> pre(nums.size(), 1);
        vector<int> suf(nums.size(), 1);

        int sz = nums.size();
        for (int i = 0; i < sz - 1; i++) {
            pre[i + 1] = pre[i] * nums[i];
            suf[sz - i - 2] = suf[sz - i - 1] * nums[sz - i - 1];
        }

        for (int i = 0; i < sz; i++) {
            ans.push_back(pre[i]*suf[i]);
        }
        return ans;
    }
};