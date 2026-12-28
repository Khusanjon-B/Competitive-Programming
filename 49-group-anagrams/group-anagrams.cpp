class Solution {
public:
    vector<vector<string>> groupAnagrams(vector<string>& strs) {
        map<vector<int>, vector<string>> mp;
        vector<vector<string>> ans;
        for (string& ent : strs) {
            vector<int> letters(26, 0);
            for (char& c : ent) {
                letters[c -'a']++; 
            }
            mp[letters].push_back(ent);
            // if (ans.empty()) {
            //     ans.push_back({ent});
            // } else {
            //     int in = 0;
            //     for (vector<string>& group : ans) {
            //         if (mp[group[0]] == letters) {
            //             group.push_back(ent);
            //             in = 1;
            //             break;
            //         }
            //     }
            //     if (in == 0) {
            //         ans.push_back({ent});
            //     }

            // }
        }
        for (auto& [key, group] : mp) {
            ans.push_back(group);
        }
        return ans;
        
    }
};