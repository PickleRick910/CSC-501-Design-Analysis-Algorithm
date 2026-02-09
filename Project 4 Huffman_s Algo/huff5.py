import heapq
from collections import defaultdict

# TreeNode class to represent each node in the Huffman tree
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

# Function to encode text using the provided Huffman codes
def encode_text(text, huffman_codes):
    return "".join(huffman_codes[char] for char in text)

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

# Function to calculate the compression ratio
def calculate_compression_ratio(encoded_text, original_text):
    original_bits = len(original_text) * 8  # Assuming 8 bits per character in the original text
    compressed_bits = len(encoded_text)
    return compressed_bits / original_bits

# Function to encode and decode text with Huffman coding
def huffman_encode_and_decode(text):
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

# Function to run test cases
def run_test_cases():
    test_cases = [
        "Hello, World!",         # Test case 1: Basic sentence with punctuation
        "1234567890",            # Test case 2: Numeric characters
        "A quick brown fox jumps over the lazy dog.",  # Test case 3: Pangram with spaces and punctuation
        "This is a test... @ # !",  # Test case 4: Special characters and spaces
        "     ",                # Test case 5: Only spaces
    ]
    
    for i, text in enumerate(test_cases, 1):
        print(f"\nTest Case {i}:")
        print("Original text:", text)
        
        # Perform Huffman encoding and decoding
        huffman_codes, encoded_text, decoded_text = huffman_encode_and_decode(text)
        
        # Display the results
        print("Huffman Codes:", huffman_codes)
        print("Encoded text:", encoded_text[:100] + "..." if len(encoded_text) > 100 else encoded_text)  # Print only the first 100 characters for brevity
        print("Decoded text:", decoded_text)
        print("Compression Ratio:", calculate_compression_ratio(encoded_text, text))

# Main program to demonstrate encoding and decoding with test cases
if __name__ == "__main__":
    run_test_cases()
