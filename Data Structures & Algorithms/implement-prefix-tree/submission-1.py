class TrieNode:
    def __init__(self) -> None:
        self.children: list[Optional[TrieNode]] = [None] * 26
        self.end = False

class PrefixTree:

    def __init__(self):
        self.root = TrieNode()
        

    def insert(self, word: str) -> None:
        cur: TrieNode = self.root
        for c in word:
            idx = ord(c) - ord('a')

            if cur.children[idx] is None:
                cur.children[idx] = TrieNode()
            cur = cur.children[idx]
        cur.end = True
            

    def getNode(self, prefix: str) -> Optional[TrieNode]:
        cur: TrieNode = self.root
        for c in prefix:
            idx = ord(c) - ord('a')

            if cur.children[idx] is None:
                return None
            cur = cur.children[idx]
        return cur


    def search(self, word: str) -> bool:
        node = self.getNode(word)
        return node is not None and node.end

    def startsWith(self, prefix: str) -> bool:
        return self.getNode(prefix) is not None
        