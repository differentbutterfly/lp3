
import heapq


class Node:
    def __init__(self,ch,freq):
        self.ch = ch
        self.freq = freq
        self.left = None
        self.right = None
    
    def __lt__(self,other):
        return self.freq < other.freq

def generate_codes(node,curr_code,code_dict):
    if node is None:
        return
    if node.left == None and node.right == None:
        code_dict[node.ch] = curr_code or "0"
        return

    generate_codes(node.left, curr_code+"0", code_dict)
    generate_codes(node.right, curr_code+"1", code_dict)


def build_tree(freq):
    heap = []
    for ch in freq:
         heapq.heappush(heap,Node(ch,freq[ch]))

    while len(heap) > 1:
        left = heapq.heappop(heap)
        right = heapq.heappop(heap)

        parent = Node("-",left.freq+right.freq)
        parent.left = left
        parent.right = right

        heapq.heappush(heap, parent)

    code_dict = {}
    generate_codes(heap[0],"",code_dict)

    return code_dict



def main():
    text = input("enter text to encode: ")

    if not text:
        print("text cannot be empty")
    else:
        freq = {}
        for ch in text:
            freq[ch] = freq.get(ch,0) + 1

        codes = build_tree(freq)

        print("\nchracter\tfrequency\thuffman code")
        
        for ch in codes:
                print(ch,freq[ch],codes[ch],sep="\t\t")
        encoding = ""
        for ch in text:
             encoding += codes[ch]
        print("encoded text is : ",encoding)

if __name__ == "__main__":
     main()