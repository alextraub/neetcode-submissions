class TrieNode:
    def __init__(self) -> None:
        self.children: List[Optional['TrieNode']] = [None] * 26
        self.end = False
            
class WordDictionary:
    def __init__(self):
        self.root = TrieNode()
        

    def addWord(self, word: str) -> None:
        cur = self.root

        for c in word:
            idx = ord(c) - ord('a')

            if not cur.children[idx]:
                cur.children[idx] = TrieNode()
            cur = cur.children[idx]
        cur.end = True


    def search(self, word: str) -> bool:
        cur = self.root

        for i, c in enumerate(word):
            if c != '.':
                idx = ord(c) - ord('a')
                if not cur.children[idx]:
                    return False
                cur = cur.children[idx]
                continue

            for idx in range(26):
                if not cur.children[idx]:
                    continue
                if self.search(word[:i] + chr(idx + ord('a')) + word[i+1:]):
                    return True
            return False
        return cur.end
            
