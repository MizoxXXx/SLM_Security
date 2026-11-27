if __name__ == '__main__':
    app.run(debug=True)<|endoftext|>#!/usr/bin/env python
# -*- coding: utf-8 -*-
# @Time    : 2019/11/11 10:32
# @Author  : tc
# @File    : 102. Binary Tree Level Order Traversal.py

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, x):
        self.val = x
        self.left = None
        self.right = None

class Solution:
    def levelOrder(self, root: TreeNode):
        if not root:
            return []
        res = []
        queue = [root]
        while queue:
            tmp = []
            for i in range(len(queue)):
                node = queue.pop(0)
                tmp.append(node.val)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            res.append(tmp)
        return res<|endoftext|>#!/usr/bin/env python
# -*- coding: utf-8 -*-
# @Time    : 2019/11/11 10:32
# @Author  : tc
# @File    : 103. Binary Tree Zigzag Level Order Traversal.py

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, x):
        self.val = x
        self.left = None
        self.right = None

class Solution:
    def zigzagLevelOrder(self, root: TreeNode):
        if not root:
            return []
        res = []
        queue = [root]
        flag = True
        while queue:
            tmp = []
            for i in range(len(queue)):
                node = queue.pop(0)
                tmp.append(node.val)
                if node.left:
                    queue.append(node.left)
                if node