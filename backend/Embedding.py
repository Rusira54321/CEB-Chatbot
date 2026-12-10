"""BGE-M3 embedding service used by the backend and ingestion scripts."""

from FlagEmbedding import BGEM3FlagModel


class EmbeddingService:
    def __init__(
        self,
        model_name: str = "BAAI/bge-m3",
        use_fp16: bool = True,
    ) -> None:
        self.model = BGEM3FlagModel(model_name, use_fp16=use_fp16)

    def encode(self, text, batch_size=12, max_length=8192):
        embeddings = self.model.encode(
            text,
            batch_size=batch_size,
            max_length=max_length,
        )["dense_vecs"]
        return embeddings
