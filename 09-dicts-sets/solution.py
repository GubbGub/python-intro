text = "The quick brown fox jumps over the lazy dog. The dog sleeps."

words = text.lower().replace(".", "").split()
print(f"Words: {len(words)}")

counts = {}
for word in words:
    counts[word] = counts.get(word, 0) + 1

top = max(counts, key=counts.get)
print(f'Most common: "{top}" ({counts[top]} times)')
print(f"Different words: {len(set(words))}")
