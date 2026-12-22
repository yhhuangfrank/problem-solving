class UnionFind:
    def __init__(self, n):
        self.par = [i for i in range(n)]
        self.rank = [0] * n

    def find(self, x):
        p = self.par[x]
        while p != self.par[p]:
            self.par[p] = self.par[self.par[p]]
            p = self.par[p]
        return p
    
    def union(self, x, y):
        p1, p2 = self.find(x), self.find(y)
        if p1 == p2:
            return False
        r1, r2 = self.rank[p1], self.rank[p2]
        if r1 > r2:
            self.par[p2] = p1
        elif r2 > r1:
            self.par[p1] = p2
        else:
            self.par[p2] = p1
            self.rank[p1] += 1
        return True
    
    def component_mapping(self):
        res = defaultdict(list)
        for n in range(len(self.par)):
            p = self.find(n)
            res[p].append(n)
        return res

class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        n = len(accounts)
        emailToAcc = {} # email -> id
        uf = UnionFind(n)
        for i, a in enumerate(accounts):
            for idx in range(1, len(a)):
                email = a[idx]
                if email not in emailToAcc:
                    emailToAcc[email] = i
                else:
                    uf.union(i, emailToAcc[email])

        component_mapping = uf.component_mapping() # p -> list of acc
        res = []
        for components in component_mapping.values():
            name = accounts[components[0]][0]
            merged = [name]
            email_set = set()
            for c in components:
                for i in range(1, len(accounts[c])):
                    email_set.add(accounts[c][i])
            merged.extend(sorted(list(email_set)))
            res.append(merged)
        return res
