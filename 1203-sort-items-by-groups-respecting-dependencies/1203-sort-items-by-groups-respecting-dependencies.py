class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        def toposort(before):  # before[v]: everything that must come before v
            after = [[] for _ in before]  # after[u]: everything that waits for u
            for v, earlier in enumerate(before):
                for u in earlier:
                    after[u].append(v)
            need = list(map(len, before))  # need[v]: how many v still waits for
            ready = [v for v, count in enumerate(need) if not count]
            for u in ready:  # the list grows while we walk it
                for v in after[u]:
                    need[v] -= 1
                    if not need[v]:
                        ready.append(v)
            return ready if len(ready) == len(before) else []  # a cycle leaves somebody waiting

        group = [g if g >= 0 else m + i for i, g in enumerate(group)]  # an item without a group is its own group
        before_groups = [[] for _ in range(m + n)]  # the groups that must come before each group
        for i, g in enumerate(group):
            before_groups[g] += [group[j] for j in beforeItems[i] if group[j] != g]

        items, groups = toposort(beforeItems), toposort(before_groups)
        rank = {g: r for r, g in enumerate(groups)}
        return sorted(items, key=lambda i: rank[group[i]]) if items and groups else []