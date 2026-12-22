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
        
        let cur = new ListNode();
        let res = cur;
        let carry = 0;
        while (l1 || l2) {
            let l1val = l1?.val || 0;
            let l2val = l2?.val || 0;
            let sum = l1val + l2val + carry;
            if (sum >= 10) {
                sum -= 10;
                carry = 1;
            } else {
                carry = 0;
            }

            // console.log({l1val,l2val,sum,carry})
            cur.val = sum;

            l1 = l1?.next;
            l2 = l2?.next;

            if (l1 || l2) {
                cur.next = new ListNode();
                cur = cur.next;
            }
        }
        if (carry === 1) {
            cur.next = new ListNode(1);
        }
        return res;
    }
}
