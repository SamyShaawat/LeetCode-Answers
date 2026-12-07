/**
 * @param {string} hamsters
 * @return {number}
 */
var minimumBuckets = function(hamsters) {
    const n = hamsters.length;
    let ans = 0, prevBucket = false;
    for (let i = 0; i < n; ++i) {
        if (hamsters[i] !== 'H') { prevBucket = false; continue; }
        if (prevBucket) { prevBucket = false; continue; }
        if (i + 1 < n && hamsters[i + 1] === '.') { ++ans; ++i; prevBucket = true; }
        else if (i > 0 && hamsters[i - 1] === '.') { ++ans; prevBucket = false; }
        else return -1;
    }
    return ans;
};