#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, m, kol;
    if (!(cin >> n >> m >> kol)) return 0;

    const long long inf = -1e18;
    const long long big = 1e15;

    vector<vector<long long>> matr(n + 1, vector<long long>(n + 1, inf));
    vector<vector<int>> sled(n + 1, vector<int>(n + 1, -1));
    vector<vector<int>> reisy(n + 1, vector<int>(n + 1, -1));

    for (int i = 1; i <= n; i++) {
        matr[i][i] = 0;
    }

    for (int i = 1; i <= m; i++) {
        int x0, x1;
        long long ves;
        cin >> x0 >> x1 >> ves;
        if (ves > matr[x0][x1]) {
            matr[x0][x1] = ves;
            sled[x0][x1] = x1;
            reisy[x0][x1] = i;
        }
    }

    vector<int> goroda(kol);
    for (int i = 0; i < kol; i++) {
        cin >> goroda[i];
    }

    for (int k = 1; k <= n; k++) {
        for (int i = 1; i <= n; i++) {
            if (matr[i][k] == inf) continue;
            for (int j = 1; j <= n; j++) {
                if (matr[k][j] == inf) continue;
                long long sum = matr[i][k] + matr[k][j];
                if (sum > big) sum = big;
                if (sum < -big) sum = -big;
                if (sum > matr[i][j]) {
                    matr[i][j] = sum;
                    sled[i][j] = sled[i][k];
                }
            }
        }
    }

    bool cycl = false;
    for (int i = 0; i < kol - 1; i++) {
        int otkuda = goroda[i];
        int kuda = goroda[i + 1];
        for (int x = 1; x <= n; x++) {
            if (matr[otkuda][x] != inf && matr[x][kuda] != inf && matr[x][x] > 0) {
                cycl = true;
                break;
            }
        }
        if (cycl) break;
    }

    if (cycl) {
        cout << "infinitely kind\n";
    } else {
        vector<int> putb;
        for (int i = 0; i < kol - 1; i++) {
            int cur = goroda[i];
            int kuda = goroda[i + 1];
            while (cur != kuda) {
                int tuda = sled[cur][kuda];
                putb.push_back(reisy[cur][tuda]);
                cur = tuda;
            }
        }

        cout << putb.size() << "\n";
        for (int i = 0; i < (int)putb.size(); i++) {
            if (i > 0) cout << ' ';
            cout << putb[i];
        }
        cout << "\n";
    }

    return 0;
}
