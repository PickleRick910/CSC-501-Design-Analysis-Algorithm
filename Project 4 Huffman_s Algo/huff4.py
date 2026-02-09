import heapq
from collections import defaultdict

# Define the TreeNode class to represent each node in the Huffman tree
class TreeNode:
    def __init__(self, char, freq):
        self.char = char
        self.freq = freq
        self.left = None
        self.right = None

    def __lt__(self, other):
        return self.freq < other.freq

# Function to build the Huffman tree from character frequencies
def build_huffman_tree(frequencies):
    priority_queue = [TreeNode(char, freq) for char, freq in frequencies.items()]
    heapq.heapify(priority_queue)

    while len(priority_queue) > 1:
        left = heapq.heappop(priority_queue)
        right = heapq.heappop(priority_queue)
        merged = TreeNode(None, left.freq + right.freq)
        merged.left = left
        merged.right = right
        heapq.heappush(priority_queue, merged)

    return heapq.heappop(priority_queue)

# Function to generate Huffman codes from the Huffman tree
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

# Function to decode a Huffman encoded text using the Huffman tree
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

# Function to encode text using the provided Huffman codes
def encode_text(text, huffman_codes):
    encoded_text = "".join(huffman_codes[char] for char in text)
    return encoded_text

# Function to demonstrate encoding and decoding of a text
def huffman_encoding_decoding_demo(text):
    # Calculate frequency of each character in the text
    frequency = defaultdict(int)
    for char in text:
        frequency[char] += 1

    # Build the Huffman tree and generate Huffman codes
    huffman_tree = build_huffman_tree(frequency)
    huffman_codes = generate_huffman_codes(huffman_tree)

    # Encode the text
    encoded_text = encode_text(text, huffman_codes)

    # Decode the text using the Huffman tree
    decoded_text = decode_text(encoded_text, huffman_tree)

    return huffman_codes, encoded_text, decoded_text

# Main program to demonstrate decoding of a Huffman encoded text
if __name__ == "__main__":
    # Sample text to encode and decode
    text = "Mohammed Furqan."

    # Perform Huffman encoding and decoding
    huffman_codes, encoded_text, decoded_text = huffman_encoding_decoding_demo(text)

    # Display the results
    print("Original text:", text)
    print("Huffman Codes:", huffman_codes)
    print("Encoded text:", encoded_text)
    print("Decoded text:", decoded_text)
    
    # Decode the text separately using the Huffman tree
    # This assumes that we already have the Huffman tree (or codes)
    decoded_text = decode_text(encoded_text, build_huffman_tree({'h': 1, 'e': 1, 'l': 3, 'o': 2, 'w': 1, 'r': 1, 'd': 1, ' ': 1}))
    print("Decoded text (separately):", decoded_text)
