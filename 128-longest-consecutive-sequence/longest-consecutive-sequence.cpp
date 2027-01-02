#include <bits/stdc++.h>

class Solution {
public:
    int longestConsecutive(vector<int>& nums) {
        unordered_set<int> seen(nums.begin(), nums.end());

        int mx = 0;
        for (int n : seen) {
            if (!seen.count(n-1)) {
                int curr = 1; 
                int i = 1;
                while (seen.count(n + i)) {
                    curr++;
                    i++;
                }
                mx = max(mx, curr);
            }
        }
        return mx;
    }
};