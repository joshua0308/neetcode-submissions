class Solution {
    /**
     * @param {string[]} strs
     * @return {string[][]}
     */
    groupAnagrams(strs) {
        const map = new Map();
        for (let str of strs) {
            // sort str
            // put in the bucket
            let sorted = str.split('').sort().join('');
            if (!map.has(sorted)) {
                map.set(sorted, [str])
            } else {
                map.get(sorted).push(str)
            }
        }
        console.log(Array.from(map.values()))
        return Array.from(map.values());
    }
}
