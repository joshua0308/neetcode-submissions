/**
 * Definition for a binary tree node.
 * class TreeNode {
 *     constructor(val = 0, left = null, right = null) {
 *         this.val = val;
 *         this.left = left;
 *         this.right = right;
 *     }
 * }
 */

class Solution {
    /**
     * @param {number[]} preorder
     * @param {number[]} inorder
     * @return {TreeNode}
     */
    buildTree(preorder, inorder) {
        let map = new Map();
        for (let i=0; i<inorder.length; i++) {
            map.set(inorder[i],i)
        }
        let preIdx = 0;
        console.log(map)
        function dfs(l,r) {
            // l,r are inorder ranges
            if (l>r) {
                return null;
            }
            let rootVal = preorder[preIdx]
            let root = new TreeNode(rootVal)
            let mid = map.get(rootVal)

            // console.log({preIdx, rootVal})

            preIdx++;
            // this preorder idx is so tricky
            // this works because the recursion goes in preorder
            // so preIdx aligns with the recursion order

            root.left = dfs(l,mid-1);
            root.right = dfs(mid+1,r);
            return root;
        }
        return dfs(0,inorder.length-1)
    }

    buildTreeUseBothInorderAndPreorderIndex(preorder, inorder) {
        // use pointers and idx lookup (for inorder)
        const map = new Map();
        for (let i=0; i<inorder.length; i++) {
            map.set(inorder[i], i)
        }

        function dfs(inL, inR, preL, preR) {
            if (inR-inL<=0) {
                return null;
            } else if (inR-inL===1) {
                return new TreeNode(inorder[inL])
            }

            let node = new TreeNode(preorder[preL])
            let idx = map.get(preorder[preL])
            let leftSize = idx-inL

            node.left =  dfs(inL,   idx,   preL+1,          preL+leftSize+1)
            node.right = dfs(idx+1, inR,   preL+leftSize+1, preR)
            return node;
        }
        return dfs(0,inorder.length,0,preorder.length)
        // time: n
        // time in each level is constant, at worst, there can be n levels
        // space: n (one for the hash, one for the recursion)
    }

    buildTreeRecursive(preorder, inorder) {
        // preorder: [1,2,3,4]
        // inorder: [2,1,3,4]
        console.log({preorder,inorder})
        if (preorder.length === 1) {
            return new TreeNode(preorder[0]);
        } else if (preorder.length === 0) {
            return null
        }

        const root = new TreeNode(preorder[0]);
        let rootIdx = inorder.indexOf(preorder[0]);
        // time: linear (indexOf)

        // time: linear (slice)
        let leftPreorder = preorder.slice(1,rootIdx+1);
        let leftInorder = inorder.slice(0,rootIdx);
        let rightPreorder = preorder.slice(rootIdx+1);
        let rightInorder = inorder.slice(rootIdx+1);

        root.left = this.buildTree(leftPreorder,leftInorder)
        root.right = this.buildTree(rightPreorder,rightInorder)
        return root;
    }
    // at each level, work is linear
    // how many levels are there?
    // in a balanced tree, there are log n levels
    // in a skewed tree, there are n levels
    // so worst case is n^2
}
