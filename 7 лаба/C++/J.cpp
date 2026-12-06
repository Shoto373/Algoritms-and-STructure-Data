#include <iostream>
#include <vector>
#include <queue>
#include <utility>

using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, k;
    if (!(cin >> n >> k)) return 0;

    vector<vector<pair<int, int>>> g(n + 1);
    for (int i = 0; i < k; i++) {
        int x0, x1, dlina;
        cin >> x0 >> x1 >> dlina;
        g[x0].push_back({x1, dlina});
        g[x1].push_back({x0, dlina});
    }

    int nachalo, konec;
    cin >> nachalo >> konec;

    const long long inf = 1e18;
    vector<long long> rasst(n + 1, inf);
    rasst[nachalo] = 0;

    priority_queue<pair<long long, int>, vector<pair<long long, int>>, greater<pair<long long, int>>> heapp;
    heapp.push({0, nachalo});

    while (!heapp.empty()) {
        long long d = heapp.top().first;
        int x = heapp.top().second;
        heapp.pop();

        if (x == konec) break;
        if (d > rasst[x]) continue;

        for (int i = 0; i < (int)g[x].size(); i++) {
            int tuda = g[x][i].first;
            int dlina = g[x][i].second;
            if (rasst[x] + dlina < rasst[tuda]) {
                rasst[tuda] = rasst[x] + dlina;
                heapp.push({rasst[tuda], tuda});
            }
        }
    }

    if (rasst[konec] == inf) {
        cout << -1 << "\n";
    } else {
        cout << rasst[konec] << "\n";
    }

    return 0;
}
