#include <bits/stdc++.h>

class Solution {
public:
    int longestConsecutive(vector<int>& nums) {
        if (nums.size() == 0) return 0;
        
        unordered_set st(nums.begin(), nums.end());
        int m = 0;
        for (int n : st) {

            if (st.count(n-1)) continue;
            int curm = 1;
            int i = 1;
            while (true) {
                if (st.count(n + i)) {
                    curm++;
                    i++;
                } else {
                    break;
                }
            }

            m = max(m, curm);

        }
        return m;
    }
};