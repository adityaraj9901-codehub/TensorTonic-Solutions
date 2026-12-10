from collections import Counter
def train_bpe(corpus: list[str], vocab_size: int) -> dict:
    """
    Returns a dictionary of learned vocab entries and ordered merges.
    """
    base_vocab = {
        i: bytes([i]) for i in range(256)
     }

    sequences = [
        list(text.encode("utf-8"))
        for text in corpus
    ]

    merges = []
    learned_vocab = []
    next_id = 256

    while next_id < vocab_size:

        pair_counts = Counter()

        # Count adjacent pairs
        for seq in sequences:
            for i in range(len(seq) - 1):
                pair_counts[(seq[i], seq[i + 1])] += 1

        if not pair_counts:
            break

        # Highest frequency, then lexicographically
        # greatest byte strings
        best_pair = max(
            pair_counts,
            key=lambda p: (
                pair_counts[p],
                base_vocab[p[0]],
                base_vocab[p[1]]
            )
        )

        left, right = best_pair

        # Create new token
        new_bytes = base_vocab[left] + base_vocab[right]
        base_vocab[next_id] = new_bytes

        learned_vocab.append([
            next_id,
            list(new_bytes)
        ])

        merges.append([
            left,
            right,
            next_id
        ])

        # Replace without overlapping
        new_sequences = []

        for seq in sequences:
            new_seq = []
            i = 0

            while i < len(seq):
                if (
                    i + 1 < len(seq)
                    and seq[i] == left
                    and seq[i + 1] == right
                ):
                    new_seq.append(next_id)
                    i += 2
                else:
                    new_seq.append(seq[i])
                    i += 1

            new_sequences.append(new_seq)

        sequences = new_sequences
        next_id += 1

    return {
        "vocab": learned_vocab,
        "merges": merges
    }

    pass
