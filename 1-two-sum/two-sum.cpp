class Solution {
public:
    vector<int> twoSum(vector<int>& nums, int target) {
        vector<int> ans;
        unordered_map<int, int> table;
        for (int i = 0; i < static_cast<int>(nums.size()); i++){
            if (table.contains(target - nums[i])){
                ans.push_back(table[target-nums[i]]);
                ans.push_back(i);
                return ans;
            }
            table[nums[i]] = i;
        }
        return {};
    }
};