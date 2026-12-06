#include <iostream>
#include <vector>
#include <queue>
#include <utility>

using namespace std;

struct Rebro {
    int tuda;
    int vremya;
    long long max_ves;
};

int n, m;
vector<vector<Rebro>> g;

bool mozhno(long long kruzhek) {
    long long ves_gruza = 3000000LL + kruzhek * 100LL;
    const int inf = 1441;
    vector<int> rasst(n + 1, inf);
    rasst[1] = 0;

    priority_queue<pair<int, int>, vector<pair<int, int>>, greater<pair<int, int>>> heapp;
    heapp.push({0, 1});

    while (!heapp.empty()) {
        int rasst_x = heapp.top().first;
        int x = heapp.top().second;
        heapp.pop();

        if (x == n) return true;
        if (rasst_x > rasst[x]) continue;

        for (int i = 0; i < (int)g[x].size(); i++) {
            int tuda = g[x][i].tuda;
            int vremya = g[x][i].vremya;
            long long max_ves = g[x][i].max_ves;
            if (max_ves >= ves_gruza && rasst_x + vremya < rasst[tuda]) {
                rasst[tuda] = rasst_x + vremya;
                heapp.push({rasst[tuda], tuda});
            }
        }
    }

    return false;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    if (!(cin >> n >> m)) return 0;

    g.assign(n + 1, vector<Rebro>());
    for (int i = 0; i < m; i++) {
        int x0, x1, vremya;
        long long max_ves;
        cin >> x0 >> x1 >> vremya >> max_ves;
        g[x0].push_back({x1, vremya, max_ves});
        g[x1].push_back({x0, vremya, max_ves});
    }

    long long l = 0;
    long long r = 10000000;
    long long kruzhek = 0;

    while (l <= r) {
        long long mid = (l + r) / 2;
        if (mozhno(mid)) {
            kruzhek = mid;
            l = mid + 1;
        } else {
            r = mid - 1;
        }
    }

    cout << kruzhek << "\n";

    return 0;
}
