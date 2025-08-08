#student name: Ryan Jung
#student number: 79324828

import threading

def sortingWorker(firstHalf: bool) -> None:
    """
       If param firstHalf is True, the method
       takes the first half of the shared list testcase,
       and stores the sorted version of it in the shared 
       variable sortedFirstHalf.
       Otherwise, it takes the second half of the shared list
       testcase, and stores the sorted version of it in 
       the shared variable sortedSecondHalf.
       The sorting is ascending and you can choose any
       sorting algorithm of your choice and code it.
    """ 
    # Use B+ tree to sort the list
    class BPlusTreeNode:
        def __init__(self, leaf=False):
            self.leaf = leaf
            self.keys = []
            self.children = []

    # B+ tree class
    class BPlusTree:
        def __init__(self, t):
            self.root = BPlusTreeNode(True)
            self.t = t

        # used to insert a key in the tree
        def insert(self, key):
            root = self.root
            # if the root is full then the tree grows in height
            if len(root.keys) == (2 * self.t) - 1:
                temp = BPlusTreeNode()
                self.root = temp
                temp.children.append(root)
                self.split_child(temp, 0)
                self.insert_non_full(temp, key)
            else:
                self.insert_non_full(root, key)

        # used to insert a key in the tree when the root is not full
        def insert_non_full(self, node, key):
            i = len(node.keys) - 1
            if node.leaf:
                node.keys.append((None, None))
                while i >= 0 and key < node.keys[i]:
                    node.keys[i + 1] = node.keys[i]
                    i -= 1
                node.keys[i + 1] = key
            else:
                while i >= 0 and key < node.keys[i]:
                    i -= 1
                i += 1
                if len(node.children[i].keys) == (2 * self.t) - 1:
                    self.split_child(node, i)
                    if key > node.keys[i]:
                        i += 1
                self.insert_non_full(node.children[i], key)

        # used to split the child of the node when it is full
        def split_child(self, parent, i):
            t = self.t
            node = parent.children[i]
            new_node = BPlusTreeNode(node.leaf)
            parent.children.insert(i + 1, new_node)
            parent.keys.insert(i, node.keys[t - 1])
            new_node.keys = node.keys[t:(2 * t) - 1]
            node.keys = node.keys[0:t - 1]
            if not node.leaf:
                new_node.children = node.children[t:2 * t]
                node.children = node.children[0:t - 1]

        # used to traverse the tree and return the keys
        def traverse(self, node, result):
            if node.leaf:
                result.extend(node.keys)
            else:
                for i in range(len(node.keys)):
                    self.traverse(node.children[i], result)
                    result.append(node.keys[i])
                self.traverse(node.children[len(node.keys)], result)

    # used to sort the list using B+ tree class generated above
    def b_plus_tree_sort(arr):
        bpt = BPlusTree(3)
        for item in arr:
            bpt.insert(item)
        sorted_arr = []
        bpt.traverse(bpt.root, sorted_arr)
        return sorted_arr
    
    if firstHalf:
        sortedFirstHalf[:] = b_plus_tree_sort(testcase[:len(testcase)//2])
    else:
        sortedSecondHalf[:] = b_plus_tree_sort(testcase[len(testcase)//2:])
    
def mergingWorker() -> None:
    """ This function uses the two shared variables 
        sortedFirstHalf and sortedSecondHalf, and merges/sorts
        them into a single sorted list that is stored in
        the shared variable sortedFullList.
    """
    # use a simple merge sort to merge the two sorted lists
    def merge_sort(arr1, arr2):
        i = 0
        j = 0
        result = []
        while i < len(arr1) and j < len(arr2):
            if arr1[i] < arr2[j]:
                result.append(arr1[i])
                i += 1
            else:
                result.append(arr2[j])
                j += 1
        result.extend(arr1[i:])
        result.extend(arr2[j:])
        return result
    
    SortedFullList[:] = merge_sort(sortedFirstHalf, sortedSecondHalf)

if __name__ == "__main__":
    #shared variables
    testcase = [8,5,7,7,4,1,3,2]
    sortedFirstHalf: list = []
    sortedSecondHalf: list = []
    SortedFullList: list = []
    
    #to implement the rest of the code below, as specified 
    #use threading
    t1 = threading.Thread(target=sortingWorker, args=(True,))
    t2 = threading.Thread(target=sortingWorker, args=(False,))
    
    #start the sorting threads
    t1.start()
    t2.start()
    
    #wait for the sorting threads to finish
    t1.join()
    t2.join()
    
    #create the merging thread
    t3 = threading.Thread(target=mergingWorker)
    #start the merging thread
    t3.start()
    t3.join()

    #as a simple test, printing the final sorted list
    print("The final sorted list is ", SortedFullList)