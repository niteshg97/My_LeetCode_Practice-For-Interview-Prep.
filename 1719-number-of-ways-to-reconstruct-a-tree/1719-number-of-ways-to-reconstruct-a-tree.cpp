class Solution {
public:
    int checkWays(vector<vector<int>>& pairs) {
        unordered_map<int, unordered_set<int>> adj;
        for (auto& p : pairs) {
            adj[p[0]].insert(p[1]);
            adj[p[1]].insert(p[0]);
        }
        int n = adj.size();
        int root = -1;
        for (auto& [node, neighbors] : adj) {
            if (neighbors.size() == n - 1) {
                root = node;
                break;
            }
        }
        if (root == -1) {
            return 0;
        }
        int ans = 1;
        for (auto& [node, neighbors] : adj) {
            if (node == root) {
                continue;
            }
            int degree = neighbors.size();
            int parent = -1;
            int parentDegree = INT_MAX;
            for (int v : neighbors) {
                int d = adj[v].size();
                if (d >= degree && d < parentDegree) {
                    parent = v;
                    parentDegree = d;
                }
            }
            if (parent == -1) {
                return 0;
            }
            for (int v : neighbors) {
                if (v == parent) {
                    continue;
                }
                if (!adj[parent].count(v)) {
                    return 0;
                }
            }
            if (parentDegree == degree) {
                ans = 2;
            }
        }
        return ans;
    }
};
