class Solution {
    /**
     * @param {number[]} damage
     * @param {number} armor
     * @return {number}
     */
    minimumHealth(damage, armor) {
        // dp solution
        let noArmor = 0;
        let usedArmor = 0;

        // at each step, there are two decisions
        // use armor or not
        for (let d of damage) {
            // used armor takes the min of:
            // 1. using armor at this stage (uses no armor health to "refresh" this var)
            // 2. armor already used
            // at each stage, if we find the min, update the min and continue
            usedArmor = Math.min(usedArmor + d, noArmor + Math.max(0, d-armor))
            
            // no armor is only used to compute used armor value
            noArmor += d
        }
        return usedArmor+1;
        // time: n
        // space: constant
    }

    minimumHealthGreedy(damage, armor) {
        // can use armor only once
        // take damage[i] at each level. can't reach 0 health
        // always ending with 1 health at the end of the game will get you min health
        // without armor, min health is sum of damages + 1
        // pick one stage where we want to apply the armor
        // damage:     [ 4,  8, 2]     armor: 10
        // min health: [15, 11, 3]
        // applying armor where it will save the most health
        // min of full armor OR max damage (if max damange is lower than armor, it will only apply max damage amount)

        // damage:     [ 10,   8,  2]     armor: 10
        // min health: [ 21,  11,  3]

        let max = damage[0];
        let sum = 0;
        for (let i=0; i<damage.length; i++) {
            max = Math.max(max,damage[i])
            sum += damage[i]
        }

        return sum+1 - Math.min(armor,max)
        // time: linear
        // space: constant
    }
}
