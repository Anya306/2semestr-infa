'''
from collections import deque

alphabet = 'ab'


class Node:
    def __init__(self):
        self.children = {}
        self.to = {}
        self.sufflink = None
        self.compressed_sufflink = None
        self.output = None


class AhoCorasick:
    def __init__(self):
        self.root = Node()

    def add(self, s):
        v = self.root
        for c in s:
            if c in v.children:
                v = v.children[c]
            else:
                new_v = Node()
                v.children[c] = new_v
                v = new_v
        v.output = s

    def build_trie(self, words):
        for word in words:
            self.add(word)
        self.build_links()

    def build_links(self):
        queue = deque()
        self.root.sufflink = self.root
        self.root.compressed_sufflink = self.root
        for char in alphabet:
            if char in self.root.children:
                self.root.to[char] = self.root.children[char]
            else:
                self.root.to[char] = self.root
        for i in self.root.children:
            cur = self.root.children[i]
            cur.sufflink = self.root
            cur.compressed_sufflink = self.root
            queue.append(cur)
        while queue:
            current = queue.popleft()
            for char in alphabet:
                if char in current.children:
                    current.to[char] = current.children[char]
                else:
                    current.to[char] = current.sufflink.to[char]
            for i in current.children:
                current_child = current.children[i]
                current_child.sufflink = current.sufflink.to[i]
                queue.append(current_child)
                if current_child.sufflink.output is not None:
                    current_child.compressed_sufflink = current_child.sufflink
                else:
                    current_child.compressed_sufflink = current_child.sufflink.compressed_sufflink

    def find(self, text):
        cur_node = self.root()
        result = {}
        for i, char in enumerate(text):
            cur_node = cur_node.to[char]
            temp = cur_node
            while temp != self.root():
                if temp.output:
                    if temp.output in result:
                        result[temp.output].add(i)
                    else:
                        result[temp.output] = {i}
                temp = temp.compressed_sufflink
        return result

    def find_min(self, L, words):
        for word in words:
            self.add(word)
        self.build_links()

    def dfs(self, start, word, L):
        if len(word) == L:
            return word
        for i in alphabet:
            if not start.to[i].output and not start.to[i].compressed_sufflink.output:
                res = self.dfs(start.to[i], word + i, L)
                if res:
                    return res
        return False

    def search(self, s):
        v = self.root
        cnt = 0
        while cnt < len(s):
            c = s[cnt]
            if c not in v.children:
                return False
            v = v.children[c]
            cnt += 1
        if v.output is not None:
            return True
        return False

    def delete(self, s):
        path = []
        v = self.root
        cnt = 0
        while cnt < len(s):
            c = s[cnt]
            if c not in v.children:
                return
            v = v.children[c]
            path.append(v)
            cnt += 1
        if v.output is None:
            return
        v.output = None
        count = len(path) - 1
        while count > 0:
            cur = path[count]
            parent = path[count - 1]
            ch_del = s[count - 1]
            if len(cur.children) == 0 and cur.output is None:
                del parent.children[ch_del]
            else:
                break
            count = count - 1
        if len(path) > 0:
            s1 = path[0]
            if len(s1.children) == 0 and s1.output is None:
                ch1 = s[0]
                if ch1 in self.root.children:
                    del self.root.children[ch1]

#задача 1
'''

'''
def prefix(s):
    p = [0] * len(s)
    for i in range(1, len(s)):
        k = p[i - 1]
        while k > 0 and s[k] != s[i]:
            k = p[k - 1]
        if s[k] == s[i]:
            k += 1
        p[i] = k
    return p


a = input().split()
while len(a) > 1:
    maxi = 0
    l = 0
    r = 1
    for i in range(len(a)):
        for j in range(len(a)):
            if i == j:
                continue
            else:
                mas = prefix(a[j] + '#' + a[i])
                le = mas[-1]
            if le > maxi:
                maxi = le
                l = i
                r = j
    res = a[l] + a[r][maxi:]
    new_a = []
    for x in range(len(a)):
        if x != l and x != r:
            new_a.append(a[x])
    new_a.append(res)
    a = new_a
    a.append(res)
print(a[0])
# задача 3
'''

'''
def prefix(s):
    p = [0] * len(s)
    for i in range(1, len(s)):
        k = p[i - 1]
        while k > 0 and s[k] != s[i]:
            k = p[k - 1]
        if s[k] == s[i]:
            k += 1
        p[i] = k
    return p

s = input()
n = len(s)
p = prefix(s)
mas = [1] * (n + 1)
for i in range(n - 1, -1, -1):
    l = p[i]
    if l > 0:
        mas[l] += mas[i + 1]
for x in range(1, n + 1):
    print(mas[x], end=' ')
# задача 4
'''

'''
def prefix(s):
    p = [0] * len(s)
    for i in range(1, len(s)):
        k = p[i - 1]
        while k > 0 and s[k] != s[i]:
            k = p[k - 1]
        if s[k] == s[i]:
            k += 1
        p[i] = k
    return p

text = input()
s = input()
n = len(s)
res = []
for i in range(n):
    mas = s[i:] + s[:i]
    st = mas + '#' + text
    p = prefix(st)
    cnt = 0
    for j in range(n + 1, len(st)):
        if p[j] == n:
            cnt += 1
    res.append(cnt)
for x in range(len(res)):
    print(res[x], end=' ')
# задача 2
'''

'''
text = input()
s = input()
n = len(s)
for i in range(len(text) - n + 1):
    flag = True
    for j in range(n):
        if s[j] != '?' and s[j] != text[i + j]:
            flag = False
            break
    if flag:
        print(i, end=' ')
# задача 5
'''
