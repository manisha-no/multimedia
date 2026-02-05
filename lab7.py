import heapq
from collections import Counter

# Huffman Tree Node
class HuffmanNode:
    def __init__(self, char, freq):
        self.char = char
        self.freq = freq
        self.left = None
        self.right = None

    def __lt__(self, other):
        return self.freq < other.freq


# Build Huffman Tree
def build_huffman_tree(text):
    frequency = Counter(text)
    heap = []

    for char, freq in frequency.items():
        heapq.heappush(heap, HuffmanNode(char, freq))

    while len(heap) > 1:
        left = heapq.heappop(heap)
        right = heapq.heappop(heap)

        merged = HuffmanNode(None, left.freq + right.freq)
        merged.left = left
        merged.right = right

        heapq.heappush(heap, merged)

    return heap[0]


# Generate Huffman Codes
def generate_codes(node, code="", codes=None):
    if codes is None:
        codes = {}

    if node is None:
        return

    if node.char is not None:
        codes[node.char] = code

    generate_codes(node.left, code + "0", codes)
    generate_codes(node.right, code + "1", codes)

    return codes


# Encode Text
def huffman_encode(text):
    root = build_huffman_tree(text)
    codes = generate_codes(root)

    encoded_text = ""
    for char in text:
        encoded_text += codes[char]

    return encoded_text, root, codes


# Decode Text
def huffman_decode(encoded_text, root):
    decoded_text = ""
    current = root

    for bit in encoded_text:
        if bit == "0":
            current = current.left
        else:
            current = current.right

        if current.char is not None:
            decoded_text += current.char
            current = root

    return decoded_text


# ----------------- MAIN PROGRAM -----------------
if __name__ == "__main__":
    print("----- HUFFMAN CODING (LOSSLESS COMPRESSION) -----\n")

    text = input("Enter the text to compress: ")

    encoded, tree, codes = huffman_encode(text)

    print("\nHuffman Codes:")
    for char, code in codes.items():
        print(f"'{char}' : {code}")

    print("\nCompressed (Encoded) Data:")
    print(encoded)

    decoded = huffman_decode(encoded, tree)

    print("\nDecompressed (Decoded) Text:")
    print(decoded)

    if text == decoded:
        print("\n✔ Compression successful! Original text recovered.")
    else:
        print("\n✘ Compression failed.")