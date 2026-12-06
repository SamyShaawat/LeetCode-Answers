class Solution {
    public int[][] validArrangement(int[][] pairs) {
        int n = pairs.length;
        Map<Integer, ArrayDeque<Integer>> g = new HashMap<>(n * 2);
        Map<Integer, Integer> deg = new HashMap<>(n * 2);
        for (int[] p : pairs) {
            g.computeIfAbsent(p[0], k -> new ArrayDeque<>()).push(p[1]);
            deg.merge(p[0], 1, Integer::sum);
            deg.merge(p[1], -1, Integer::sum);
        }
        int start = pairs[0][0];
        for (Map.Entry<Integer, Integer> e : deg.entrySet())
            if (e.getValue() == 1) { start = e.getKey(); break; }
        int[] stk = new int[n + 1], path = new int[n + 1];
        int top = 0, len = 0;
        stk[top++] = start;
        while (top > 0) {
            ArrayDeque<Integer> e = g.get(stk[top - 1]);
            if (e != null && !e.isEmpty()) stk[top++] = e.pop();
            else path[len++] = stk[--top];
        }
        int[][] res = new int[n][];
        for (int i = 0; i < n; i++) res[i] = new int[]{path[n - i], path[n - i - 1]};
        return res;
    }
}
