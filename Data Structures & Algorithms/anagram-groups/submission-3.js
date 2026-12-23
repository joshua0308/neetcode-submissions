class Solution {
    /**
     * @param {string[]} strs
     * @return {string[][]}
     */
    groupAnagrams(strs) {
        // console.log({arr,len:arr.length})
        // console.log('a'.charCodeAt(), 'z'.charCodeAt())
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
        // console.log({map})
        return Array.from(map.values())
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
        // space: n
        // where n is array length and m is longest string
    }
}
