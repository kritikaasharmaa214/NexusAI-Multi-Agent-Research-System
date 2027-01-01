import numpy as np
import faiss
import fitz

from sentence_transformers import SentenceTransformer
from src.config import settings


class RAGEngine:

    def __init__(self):

        self.model = SentenceTransformer(
            settings.embedding_model
        )

        self.dimension = (
            self.model.get_sentence_embedding_dimension()
        )

        self.index = faiss.IndexFlatIP(self.dimension)
        self.documents = []

    def chunk_text(self, text):

        words = text.split()

        chunk_size = settings.chunk_size
        overlap = settings.chunk_overlap

        if not 0 <= overlap < chunk_size:
            raise ValueError("Invalid chunk configuration.")

        step = chunk_size - overlap

        chunks = []

        for i in range(0, len(words), step):

            chunk = " ".join(words[i:i + chunk_size])

            if chunk:
                chunks.append(chunk)

            if i + chunk_size >= len(words):
                break

        return chunks

    def add_document(self, text, source="Unknown"):

        chunks = self.chunk_text(text)

        if not chunks:
            return 0

        embeddings = self.model.encode(
            chunks,
            normalize_embeddings=True
        )

        embeddings = np.asarray(
            embeddings,
            dtype=np.float32
        )

        self.index.add(embeddings)

        for chunk in chunks:

            self.documents.append({
                "source": source,
                "text": chunk
            })

        return len(chunks)

    def process_pdf(self, file_path):

        pages = []

        with fitz.open(file_path) as document:

            for page in document:
                pages.append(page.get_text())

        text = "\n".join(pages)

        return self.add_document(
            text,
            source=str(file_path)
        )

    def retrieve(self, query, top_k=5):

        if self.index.ntotal == 0 or top_k <= 0:
            return []

        query_embedding = self.model.encode(
            [query],
            normalize_embeddings=True
        )

        query_embedding = np.asarray(
            query_embedding,
            dtype=np.float32
        )

        k = min(top_k, self.index.ntotal)

        scores, indices = self.index.search(
            query_embedding,
            k
        )

        results = []

        for score, index in zip(scores[0], indices[0]):

            if index < 0:
                continue

            document = self.documents[index]

            results.append({
                "source": document["source"],
                "text": document["text"],
                "similarity": float(score)
            })

        return results

    def get_statistics(self):

        return {
            "total_chunks": len(self.documents),
            "vector_dimension": self.dimension,
            "indexed_vectors": self.index.ntotal,
            "embedding_model": settings.embedding_model
        }
