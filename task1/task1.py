import numpy as np

def semantic_search_engine(query, documents):
    
    def fake_embedding(text):
        return np.array([hash(text) % 1000], dtype=float)

    query_vec = fake_embedding(query)

    similarities = []
    for doc in documents:
        doc_vec = fake_embedding(doc)
        similarity = np.dot(query_vec, doc_vec)
        similarities.append((similarity, doc))

    similarities.sort(reverse=True)
    return similarities[0][1]


if __name__ == "__main__":
    documents = [
        "Horario de apertura de lunes a viernes de 9 a 18.",
        "Realizamos envíos en 24-48 horas con GLS.",
        "Aceptamos devoluciones durante 14 días.",
        "Hacemos piñatas personalizadas por encargo."
    ]

    query = "¿Cuánto tarda el envío?"
    result = semantic_search_engine(query, documents)

    print("Resultado más relevante:")
    print(result)