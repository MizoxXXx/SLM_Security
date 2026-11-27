import openai



def get_embeddings(text):
    '''
    Calculate the embeddings for the text provided as parameter using the OpenAI's 'text-embedding-ada-002' model.
    Then, return a list of the embeddings.
    '''
    response = openai.Embedding.create(
        model="text-embedding-ada-002",
        input=[text]
    )
    return response['data'][0]['embedding']


def get_similarity(text1, text2):
    '''
    Calculate the similarity between the embeddings of the text1 and text2.
    '''
    return np.dot(get_embeddings(text1), get_embeddings(text2))


def get_most_similar(text, texts):
    '''
    Calculate the similarity between the text and all the texts in the texts list.
    Then, return the most similar text.
    '''
    similarities = [get_similarity(text, t) for t in texts]
    return texts[np.argmax(similarities)]


def get_most_similar_index(text, texts):
    '''
    Calculate the similarity between the text and all the texts in the texts list.
    Then, return the index of the most similar text.
    '''
    similarities = [get_similarity(text, t) for t in texts]
    return np.argmax(similarities)


def get_most_similar_texts(text, texts, n):
    '''
    Calculate the similarity between the text and all the texts in the texts list.
    Then, return the n most similar texts.
    '''
    similarities = [get_similarity(text, t) for t in texts]
    return [texts[i] for i in np.argsort(similarities)[-n:]]


def get_most_similar_indexes(text, texts, n):
    '''
    Calculate the similarity between the text and all the texts in the texts list.
    Then, return the indexes of the n most similar texts.
    '''
    similarities = [get_similarity(text, t) for t in texts]
    return np.argsort(similarities)[-n:]


def get_most_similar_texts_indexes(text, texts, n):
    '''
    Calculate the similarity between the text and all the texts in the texts list.
    Then, return the indexes of the n most similar texts.
    '''
    similarities = [get_similarity(text, t) for t in texts]
    return [i for i in np.argsort(similarities)[-n:]]

