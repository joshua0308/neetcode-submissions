class Solution {
    /**
     * @param {number[]} damage
     * @param {number} armor
     * @return {number}
     */
    minimumHealth(damage, armor) {
        // can use armor only once
        // take damage[i] at each level. can't reach 0 health
        // always ending with 1 health at the end of the game will get you min health
        // without armor, min health is sum of damages + 1
        // pick one stage where we want to apply the armor
        // damage:     [ 4,  8, 2]     armor: 10
        // min health: [15, 11, 3]
        // applying armor where it will save the most health

        // damage:     [ 10,   8,  2]     armor: 10
        // min health: [ 21,  11,  3]

        // let sum = damage.reduce((acc,cur) => acc+cur,0)

        let max = damage[0];
        let sum = 0;
        for (let i=0; i<damage.length; i++) {
            max = Math.max(max,damage[i])
            sum += damage[i]
        }
        // console.log({sum,max})
        return sum+1 - Math.min(armor,max)

    }
}
