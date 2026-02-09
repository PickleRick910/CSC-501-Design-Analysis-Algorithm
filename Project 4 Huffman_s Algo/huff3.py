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
        if char in huffman_codes:
            encoded_text += huffman_codes[char]
        else:
            # Ignore characters not found in the Huffman codes
            continue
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

def calculate_compression_ratio(encoded_text, original_text):
    original_bits = len(original_text) * 8  # Assuming 8 bits per character in the original text
    compressed_bits = len(encoded_text)
    return compressed_bits / original_bits

def huffman_encoding_with_actual_frequencies(text):
    frequency = defaultdict(int)
    for char in text:
        frequency[char] += 1

    huffman_tree = build_huffman_tree(frequency)
    huffman_codes = generate_huffman_codes(huffman_tree)
    encoded_text = encode_text(text, huffman_codes)

    return encoded_text, huffman_tree

def standard_frequency_estimates():
    return {
        'a': 8.17, 'b': 1.49, 'c': 2.78, 'd': 4.25, 'e': 12.70, 'f': 2.23, 'g': 2.02,
        'h': 6.09, 'i': 6.97, 'j': 0.15, 'k': 0.77, 'l': 4.03, 'm': 2.41, 'n': 6.75,
        'o': 7.51, 'p': 1.93, 'q': 0.10, 'r': 5.99, 's': 6.33, 't': 9.06, 'u': 2.76,
        'v': 0.98, 'w': 2.36, 'x': 0.15, 'y': 1.97, 'z': 0.07, ' ': 13.0
    }

def normalize_frequencies(frequencies, text_length):
    total = sum(frequencies.values())
    normalized = {char: (freq / total) * text_length for char, freq in frequencies.items()}
    return normalized

def huffman_encoding_with_standard_frequencies(text):
    text = text.lower()  # Convert text to lowercase
    standard_frequencies = standard_frequency_estimates()
    normalized_frequencies = normalize_frequencies(standard_frequencies, len(text))

    huffman_tree = build_huffman_tree(normalized_frequencies)
    huffman_codes = generate_huffman_codes(huffman_tree)
    encoded_text = encode_text(text, huffman_codes)

    return encoded_text, huffman_tree

def experiment_compression_ratios(text_samples):
    compression_ratios_actual = []
    compression_ratios_standard = []

    for i, text in enumerate(text_samples):
        print(f"\nExperiment {i+1}: Actual Frequencies")
        
        # Huffman encoding using actual frequencies
        encoded_text_actual, _ = huffman_encoding_with_actual_frequencies(text)
        compression_ratio_actual = calculate_compression_ratio(encoded_text_actual, text)
        compression_ratios_actual.append(compression_ratio_actual)

        print("Compression Ratio using actual frequencies:", compression_ratio_actual)
        
        print(f"Experiment {i+1}: Standard Frequencies")
        
        # Huffman encoding using standard frequency estimates
        encoded_text_standard, _ = huffman_encoding_with_standard_frequencies(text)
        compression_ratio_standard = calculate_compression_ratio(encoded_text_standard, text)
        compression_ratios_standard.append(compression_ratio_standard)

        print("Compression Ratio using standard frequencies:", compression_ratio_standard)
        print("Difference in Compression Ratios:", abs(compression_ratio_actual - compression_ratio_standard))

    return compression_ratios_actual, compression_ratios_standard

if __name__ == "__main__":
    print("Please enter a text of approximately 1000 words:")
    text = input().lower()  # Convert input text to lowercase
    
    # Split the text into segments for multiple experiments (if needed)
    text_samples = [text]  # We use the full text as a single sample

    # Run the experiment
    compression_ratios_actual, compression_ratios_standard = experiment_compression_ratios(text_samples)

    print("\nRange of Compression Ratios with Actual Frequencies:", min(compression_ratios_actual), "to", max(compression_ratios_actual))
    print("Range of Compression Ratios with Standard Frequencies:", min(compression_ratios_standard), "to", max(compression_ratios_standard))
