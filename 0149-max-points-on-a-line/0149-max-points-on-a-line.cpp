class Solution {
public:
    int maxPoints(vector<vector<int>>& points) {
        int n = points.size();
        if (n <= 2) return n;
        int max_points = 0;
        for (int i = 0; i < n; i++) {
            map<pair<int, int>, int> slope_counts;
            int local_max = 0;
            
            for (int j = i + 1; j < n; j++) {
                int dx = points[j][0] - points[i][0];
                int dy = points[j][1] - points[i][1];
                // Normalize the slope to ensure identical lines produce the same key
                if (dx == 0) {
                    dy = 1;
                } else if (dy == 0) {
                    dx = 1;
                } else {
                    if (dx < 0) {
                        dx = -dx;
                        dy = -dy;
                    }
                    int g = std::gcd(abs(dx), abs(dy));
                    dx /= g;
                    dy /= g;
                }
                slope_counts[{dx, dy}]++;
                local_max = max(local_max, slope_counts[{dx, dy}]);
            }
            max_points = max(max_points, local_max + 1);
        }
        
        return max_points;
    }
};