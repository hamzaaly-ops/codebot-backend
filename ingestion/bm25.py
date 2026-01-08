from collections import Counter
from qdrant_client.models import SparseVector
import math

class BM25Encoder:
    def __init__(self, corpus):
        self.k1 = 1.5
        self.b = 0.75
        self.N = len(corpus)

        tokenized = [doc.split() for doc in corpus]
        self.avgdl = sum(len(t) for t in tokenized) / self.N

        self.df = Counter()
        for tokens in tokenized:
            for t in set(tokens):
                self.df[t] += 1

    def encode(self, text):
        tokens = text.split()
        tf = Counter(tokens)

        indices = []
        values = []

        for t, freq in tf.items():
            if t not in self.df:
                continue

            idf = math.log(1 + (self.N - self.df[t] + 0.5) / (self.df[t] + 0.5))
            score = idf * (freq * (self.k1 + 1)) / (
                freq + self.k1 * (1 - self.b + self.b * len(tokens) / self.avgdl)
            )

            # Stable token hashing for Qdrant
            indices.append(hash(t) & 0xffffffff)
            values.append(score)

        return SparseVector(indices=indices, values=values)
