/**
 * @param {number} n
 * @param {number} a
 * @param {number} b
 * @param {number} c
 * @return {number}
 */
var nthUglyNumber = function(n, a, b, c) {
    const gcd = (x, y) => {
        while (y) [x, y] = [y, x % y];
        return x;
    };
    const lcm = (x, y) => x / gcd(x, y) * y;
    const f = Math.floor;
    const ab = lcm(a, b), bc = lcm(b, c), ac = lcm(a, c), abc = lcm(ab, c);
    let lo = 1, hi = Math.min(2000000000, n * Math.min(a, b, c));
    while (lo < hi) {
        const m = f((lo + hi) / 2);
        if (f(m / a) + f(m / b) + f(m / c) - f(m / ab) - f(m / bc) - f(m / ac) + f(m / abc) < n) {
            lo = m + 1;
        } else {
            hi = m;
        }
    }
    return lo;
};
