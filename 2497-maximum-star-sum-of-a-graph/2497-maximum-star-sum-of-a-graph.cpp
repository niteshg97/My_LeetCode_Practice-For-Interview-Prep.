class Solution {
public:
    int maxStarSum(vector<int>& vals, vector<vector<int>>& edges, int k) {
        int n = vals.size();
        vector<vector<int>> adj(n);
        for (auto& edge : edges) {
            int u = edge[0];
            int v = edge[1];

            if (vals[v] > 0) {
                adj[u].push_back(vals[v]);
            }

            if (vals[u] > 0) {
                adj[v].push_back(vals[u]);
            }
        }
        int ans = INT_MIN;
        for (int i = 0; i < n; i++) {
            sort(adj[i].rbegin(), adj[i].rend());
            int sum = vals[i];
            for (int j = 0; j < min(k, (int)adj[i].size()); j++) {
                sum += adj[i][j];
            }
            ans = max(ans, sum);
        }
        return ans;
    }
};
