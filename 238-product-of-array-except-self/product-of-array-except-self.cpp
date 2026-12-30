class Solution {
public:
    vector<int> productExceptSelf(vector<int>& nums) {
        set<int> st;
        int sz = nums.size();
        vector<int> pre(sz);
        vector<int> suf(sz);
        for (int i = 0; i < sz; i++) {
            if (i == 0) {
                pre[i] = 1;
                suf[sz - i - 1] = 1;
            } else {
                pre[i] = pre[i - 1] * nums[i-1];
                suf[sz - i - 1] = suf[sz-i] * nums[sz-i];
            }
        }

        vector<int> ans(sz);
        for (int i = 0; i < sz; i++) {
            ans[i] = pre[i] * suf[i];
        }
        return ans;
    }
};