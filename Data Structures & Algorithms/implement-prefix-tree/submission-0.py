class TreeNode:
    def __init__(self):
        self.children = [None] * 26
        self.end = False

class PrefixTree:
    def __init__(self):
        self.root = TreeNode()
        
    def insert(self, word: str) -> None:
        cur = self.root

        for c in word:
            i = ord(c) - ord('a')
            if not cur.children[i]:
                cur.children[i] = TreeNode()
            cur = cur.children[i]
        
        cur.end = True


    def search(self, word: str) -> bool:
        cur = self.root

        for c in word:
            child = cur.children[ord(c) - ord('a')]
            if not child:
                return False
            cur = child
        
        return cur.end
        

    def startsWith(self, prefix: str) -> bool:
        cur = self.root

        for c in prefix:
            child = cur.children[ord(c) - ord('a')]
            if not child:
                return False
            cur = child
        
        return True
        