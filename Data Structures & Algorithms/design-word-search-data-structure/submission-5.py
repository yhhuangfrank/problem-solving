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
            for j in range(i, len(word)):
                char = word[j]
                if char == ".":
                    for child in node.children.values():
                        if helper(j + 1, child):
                            return True
                    return False
                else:
                    if char not in node.children:
                        return False
                    return helper(j + 1, node.children[char])
            return node.is_word
        
        return helper(0, self.root)
        
