import heapq
from collections import defaultdict, Counter
import random
import string

# Huffman Tree Node Class
class TreeNode:
    def __init__(self, char, freq):
        self.char = char
        self.freq = freq
        self.left = None
        self.right = None

    def __lt__(self, other):
        return self.freq < other.freq

# Function to Build the Huffman Tree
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

# Function to Generate Huffman Codes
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

# Function to Encode Text Using Huffman Codes
def encode_text(text, huffman_codes):
    return "".join(huffman_codes[char] for char in text)

# Function to Decode Encoded Text Using Huffman Tree
def decode_text(encoded_text, huffman_tree):
    decoded_text = ""
    current_node = huffman_tree
    for bit in encoded_text:
        current_node = current_node.left if bit == '0' else current_node.right
        if current_node.char is not None:
            decoded_text += current_node.char
            current_node = huffman_tree
    return decoded_text

# Function to Calculate Compression Ratio
def calculate_compression_ratio(encoded_text, original_text):
    original_bits = len(original_text) * 8  # Assuming 8 bits per character
    compressed_bits = len(encoded_text)
    return compressed_bits / original_bits

# Function to Generate Random Text
def generate_random_text(length):
    return ''.join(random.choices(string.ascii_lowercase + ' ', k=length))

# Standard Frequency Estimates for English Text
def standard_frequency_estimates():
    return {
        'a': 8.17, 'b': 1.49, 'c': 2.78, 'd': 4.25, 'e': 12.7, 'f': 2.23, 'g': 2.02,
        'h': 6.09, 'i': 6.97, 'j': 0.15, 'k': 0.77, 'l': 4.03, 'm': 2.41, 'n': 6.75,
        'o': 7.51, 'p': 1.93, 'q': 0.1, 'r': 5.99, 's': 6.33, 't': 9.06, 'u': 2.76,
        'v': 0.98, 'w': 2.36, 'x': 0.15, 'y': 1.97, 'z': 0.07, ' ': 13.0
    }

# Normalize Frequencies to Fit Text Length
def normalize_frequencies(frequencies):
    total = sum(frequencies.values())
    return {char: freq / total for char, freq in frequencies.items()}

# Function to Perform Huffman Encoding
def huffman_encoding(text):
    frequency = Counter(text)
    huffman_tree = build_huffman_tree(frequency)
    huffman_codes = generate_huffman_codes(huffman_tree)
    encoded_text = encode_text(text, huffman_codes)
    return huffman_codes, encoded_text, huffman_tree

# Function to Encode Text Using Standard Frequency Estimates
def huffman_with_standard_frequencies(text, standard_frequencies):
    normalized_frequencies = normalize_frequencies(standard_frequencies)
    text_frequencies = {char: normalized_frequencies.get(char, 0) * len(text) for char in text}
    huffman_tree = build_huffman_tree(text_frequencies)
    huffman_codes = generate_huffman_codes(huffman_tree)
    encoded_text = encode_text(text, huffman_codes)
    return huffman_codes, encoded_text, huffman_tree

# Experiment 1: Compression Ratios for Random Texts of ~1000 Words
def experiment_compression_ratios():
    texts = [generate_random_text(1000) for _ in range(5)]
    ratios = []
    for text in texts:
        _, encoded_text, _ = huffman_encoding(text)
        ratio = calculate_compression_ratio(encoded_text, text)
        ratios.append(ratio)
    return ratios

# Experiment 2: Sensitivity to Frequency Estimates
def experiment_sensitivity_to_frequencies():
    text = generate_random_text(1000)
    _, encoded_text_actual, _ = huffman_encoding(text)
    actual_ratio = calculate_compression_ratio(encoded_text_actual, text)
    standard_frequencies = standard_frequency_estimates()
    _, encoded_text_standard, _ = huffman_with_standard_frequencies(text, standard_frequencies)
    standard_ratio = calculate_compression_ratio(encoded_text_standard, text)
    return actual_ratio, standard_ratio

# Main Execution
if __name__ == "__main__":
    # Experiment 1: Compression Ratios
    compression_ratios = experiment_compression_ratios()
    print("Typical Compression Ratios for Huffman Encoding of ~1000 word texts:", compression_ratios)
    
    # Experiment 2: Sensitivity to Frequency Estimates
    actual_ratio, standard_ratio = experiment_sensitivity_to_frequencies()
    print("Compression Ratio using actual frequencies:", actual_ratio)
    print("Compression Ratio using standard frequencies:", standard_ratio)
    
    # Decoding Example
    sample_text = "Mohammed Furqan "
    huffman_codes, encoded_text, huffman_tree = huffman_encoding(sample_text)
    decoded_text = decode_text(encoded_text, huffman_tree)
    print("Original text:", sample_text)
    print("Encoded text:", encoded_text)
    print("Decoded text:", decoded_text)
