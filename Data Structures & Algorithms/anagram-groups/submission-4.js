class Solution {
    /**
     * @param {string[]} strs
     * @return {string[][]}
     */
    groupAnagrams(strs) {
        const map = new Map();
        
        for (let str of strs) {
            const arr = new Array(26).fill(0);
            for (let i=0; i<str.length; i++) {
                const idx = str.charCodeAt(i)-97;
                arr[idx]++;
            }
            const hash = arr.join(',')
            if (!map.has(hash)) {
                map.set(hash,[str])
            } else {
                map.get(hash).push(str)
            }
        }

        return Array.from(map.values())
        // time: n * m where n is array length and m is longest string length
        // space: n where n is array length
    }

    groupAnagramsBruteForce(strs) {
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
        return Array.from(map.values());

        // time: n * m log m
        // space: n * m
        // where n is array length and m is longest string
    }
}
