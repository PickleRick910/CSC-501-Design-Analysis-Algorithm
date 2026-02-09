import heapq
from collections import defaultdict

class TreeNode:
    def __init__(self, char, freq):
        self.char = char
        self.freq = freq
        self.left = None
        self.right = None

    def __lt__(self, other):
        return self.freq < other.freq

def build_huffman_tree(text):
    # Calculate frequency of each character in the text
    frequency = defaultdict(int)
    for char in text:
        frequency[char] += 1

    # Create a priority queue (min-heap)
    priority_queue = [TreeNode(char, freq) for char, freq in frequency.items()]
    heapq.heapify(priority_queue)

    # Build the Huffman Tree
    while len(priority_queue) > 1:
        left = heapq.heappop(priority_queue)
        right = heapq.heappop(priority_queue)
        merged = TreeNode(None, left.freq + right.freq)
        merged.left = left
        merged.right = right
        heapq.heappush(priority_queue, merged)

    return heapq.heappop(priority_queue)

def generate_huffman_codes(root):
    codes = {}

    def traverse(node, current_code):
        if node is None:
            return
        if node.char is not None:
            codes[node.char] = current_code
            return
        traverse(node.left, current_code + "0")
        traverse(node.right, current_code + "1")

    traverse(root, "")
    return codes

def encode_text(text, huffman_codes):
    encoded_text = ""
    for char in text:
        encoded_text += huffman_codes[char]
    return encoded_text

def decode_text(encoded_text, huffman_tree):
    decoded_text = ""
    current_node = huffman_tree
    for bit in encoded_text:
        if bit == '0':
            current_node = current_node.left
        else:
            current_node = current_node.right
        if current_node.char is not None:
            decoded_text += current_node.char
            current_node = huffman_tree
    return decoded_text

def huffman_encoding_decoding(text):
    huffman_tree = build_huffman_tree(text)
    huffman_codes = generate_huffman_codes(huffman_tree)

    encoded_text = encode_text(text, huffman_codes)
    decoded_text = decode_text(encoded_text, huffman_tree)

    return huffman_codes, encoded_text, decoded_text

# Example usage
if __name__ == "__main__":
    text = "My name is Mohammed Furqan, I am a Masters Student"
    
    # Encode and Decode the text
    huffman_codes, encoded_text, decoded_text = huffman_encoding_decoding(text)

    print("Original text:", text)
    print("Huffman Codes:", huffman_codes)
    print("Encoded text:", encoded_text)
    print("Decoded text:", decoded_text)
    print("Compression Ratio:", len(encoded_text) / (len(text) * 8))
