class Solution {
public:
    int maxArea(vector<int>& height) {
        
        long long mx = 0;
        long long l = 0;
        long long r = height.size() - 1;

        while (l < r) {
            if (mx < (r - l) * (height[r] < height[l] ? height[r] : height[l])) { 
                mx = (r - l) * (height[r] < height[l] ? height[r] : height[l]);
            } 
            height[l] <= height[r] ? l++ : r--;

        }

        return mx;
    }
};