import openai



def get_embeddings(text):
    '''
    Calculate the embeddings for the text provided as parameter using the OpenAI's 'text-embedding-ada-002' model.
    Then, return a list of the embeddings.
    '''
    embeddings = openai.Embedding.create(
        model="text-embedding-ada-002",
        input=[text]
    )
    return embeddings['data'][0]['embedding']


def get_similarity(text1, text2):
    '''
    Calculate the similarity between the embeddings of the two texts provided as parameters.
    Then, return the similarity.
    '''
    embeddings1 = get_embeddings(text1)
    embeddings2 = get_embeddings(text2)
    return np.dot(embeddings1, embeddings2) / (np.linalg.norm(embeddings1) * np.linalg.norm(embeddings2))


def get_similarity_matrix(texts):
    '''
    Calculate the similarity matrix between the texts provided as parameter.
    Then, return the similarity matrix.
    '''
    similarity_matrix = np.zeros((len(texts), len(texts)))
    for i in range(len(texts)):
        for j in range(len(texts)):
            similarity_matrix[i][j] = get_similarity(texts[i], texts[j])
    return similarity_matrix


def get_top_k_similar_texts(texts, k):
    '''
    Calculate the similarity matrix between the texts provided as parameter.
    Then, return the top k similar texts.
    '''
    similarity_matrix = get_similarity_matrix(texts)
    top_k_similar_texts = []
    for i in range(len(texts)):
        top_k_similar_texts.append(texts[np.argmax(similarity_matrix[i])])
    return top_k_similar_texts[:k]


def get_top_k_similar_texts_with_threshold(texts, k, threshold):
    '''
    Calculate the similarity matrix between the texts provided as parameter.
    Then, return the top k similar texts with a threshold.
    '''
    similarity_matrix = get_similarity_matrix(texts)
    top_k_similar_texts = []
    for i in range(len(texts)):
        if similarity_matrix[i][np.argmax(similarity_matrix[i])] > threshold:
            top_k_similar_texts.append(texts[np.argmax(similarity_matrix[i])])
    return top_k_similar_texts[:k]

