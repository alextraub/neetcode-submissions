a_ord = ord('a')

class TrieNode:
    def __init__(self) -> None:
        self.children = [None] * 26
        self.end = False

class PrefixTree:
    def __init__(self):
        self.root = TrieNode()
        

    def insert(self, word: str) -> None:
        cur = self.root

        for c in word:
            idx = ord(c) - a_ord
            if not cur.children[idx]:
                cur.children[idx] = TrieNode()
            cur = cur.children[idx]
        
        cur.end = True


    def getLastNode(self, prefix: str) -> Optional[TrieNode]:
        cur = self.root

        for c in prefix:
            child = cur.children[ord(c) - a_ord]

            if child:
                cur = child
            else:
                return None

        return cur

    def search(self, word: str) -> bool:
        end_node = self.getLastNode(word)
        
        return end_node is not None and end_node.end

    def startsWith(self, prefix: str) -> bool:
        return self.getLastNode(prefix) is not None
        