/**
 * Definition for singly-linked list.
 * class ListNode {
 *     constructor(val = 0, next = null) {
 *         this.val = val;
 *         this.next = next;
 *     }
 * }
 */

class Solution {
    /**
     * @param {ListNode} l1
     * @param {ListNode} l2
     * @return {ListNode}
     */
    addTwoNumbers(l1, l2) {
        // can we modify in place? doesn't matter. let's just create a new one.
        // iterate over the two lists and add as we go
        // we will have carry when the sum is greater than 10
        // while either of the list exists, we loop
        
        let dummy = new ListNode();
        let cur = dummy;
        let carry = 0;

        // if any of these conditions are true, we need to keep creating the node
        while (l1 || l2 || carry) {
            let l1val = l1?.val || 0;
            let l2val = l2?.val || 0;
            let sum = l1val + l2val + carry;
            if (sum >= 10) {
                sum -= 10;
                carry = 1;
            } else {
                carry = 0;
            }

            // cur.val = sum;
            cur.next = new ListNode(sum)

            l1 = l1?.next;
            l2 = l2?.next;
            cur = cur.next;

            // if (l1 || l2 || carry) {
            //     cur.next = new ListNode();
            //     cur = cur.next;
            // }
        }

        return dummy.next;
    }
}
