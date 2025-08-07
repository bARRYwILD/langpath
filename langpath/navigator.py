import os
import json
from langpath.embedding import get_embedding, cosine_similarity

class Navigator:
    def __init__(self, index_path="lang_index.json", root="src"):
        self.root = root
        self.index_path = index_path
        self.index = self._load_or_create_index()

    def _load_or_create_index(self):
        if os.path.exists(self.index_path):
            with open(self.index_path, "r") as f:
                return json.load(f)
        else:
            return self._index_codebase()

    def _index_codebase(self):
        entries = []
        for root, _, files in os.walk(self.root):
            for file in files:
                if file.endswith(".py"):
                    full_path = os.path.join(root, file)
                    with open(full_path, "r") as f:
                        content = f.read()
                        emb = get_embedding(content)
                        entries.append({"path": full_path, "embedding": emb})
        with open(self.index_path, "w") as f:
            json.dump(entries, f)
        return entries

    def search(self, query):
        query_vec = get_embedding(query)
        best_score = 0
        best_match = None
        for entry in self.index:
            score = cosine_similarity(query_vec, entry["embedding"])
            if score > best_score:
                best_score = score
                best_match = entry["path"]
        return best_match
