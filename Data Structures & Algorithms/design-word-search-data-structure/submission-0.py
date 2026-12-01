class TrieNode:
    def __init__(self):
        self.end = False
        self.children = [None] * 26


class WordDictionary:

    def __init__(self):
        self.root = TrieNode()
        

    def addWord(self, word: str) -> None:
        cur = self.root

        for c in word:
            i = ord(c) - ord('a')

            if not cur.children[i]:
                cur.children[i] = TrieNode()
            cur = cur.children[i]
        cur.end = True


    def search(self, word: str) -> bool:
        def dfs(i, node):
            if not node:
                return False
            
            if i >= len(word):
                return node.end
            
            if word[i] == '.':
                for child in node.children:
                    if dfs(i+1, child):
                        return True
                return False
            
            child = node.children[ord(word[i]) - ord('a')]
            if not child:
                return False
            
            return dfs(i+1, child)
            


        return dfs(0, self.root)


