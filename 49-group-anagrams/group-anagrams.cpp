class Solution {
public:
    vector<vector<string>> groupAnagrams(vector<string>& strs) {
        
        map<vector<int>, vector<string>> seen;

        for (string s : strs) {
            vector<int> l(26, 0);
            for (char c : s) {
                l[c - 'a']++;
            }
            
            seen[l].push_back(s);
        }

        vector<vector<string>> ans;
        for (const auto& [k, v] : seen) {
            ans.push_back(v);
        }
        return ans;
    }
};