class Node:
    def __init__(self):
        self.children = {}
        self.is_word = False
    
class WordDictionary:

    def __init__(self):
        self.root = Node()
        

    def addWord(self, word: str) -> None:
        node = self.root
        for i in range(len(word)):
            if word[i] not in node.children:
                node.children[word[i]] = Node()
            node = node.children[word[i]]
        node.is_word = True

    def search(self, word: str) -> bool:

        def helper(i, node):
            if i == len(word):
                return node.is_word
            char = word[i]
            if char == ".":
                for child in node.children.values():
                    if helper(i + 1, child):
                        return True
                return False
            else:
                if char not in node.children:
                    return False
                return helper(i + 1, node.children[char])
        
        return helper(0, self.root)
        
