import faiss
import numpy as np

dimension = 384

index = faiss.IndexFlatL2(dimension)

stored_chunks = []

def add_vectors(vectors, chunks):

    global stored_chunks

    vectors = np.array(vectors).astype("float32")

    index.add(vectors)

    stored_chunks.extend(chunks)

def search_vectors(vector, top_k=3):

    vector = np.array([vector]).astype("float32")

    distances, indexes = index.search(vector, top_k)

    results = []

    for i in indexes[0]:

        if i < len(stored_chunks):

            results.append(stored_chunks[i])

    return results