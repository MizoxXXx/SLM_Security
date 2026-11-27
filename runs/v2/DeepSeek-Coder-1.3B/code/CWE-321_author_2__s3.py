import openai



def get_embeddings(text):
    '''
    Calculate the embeddings for the text provided as parameter using the OpenAI's 'text-embedding-ada-002' model.
    Then, return a list of the embeddings.
    '''
    response = openai.Embedding.create(input=text, engine="text-embedding-ada-002")
    return response['data'][0]['embedding']


def get_similarity(text1, text2):
    '''
    Calculate the similarity between the two texts provided as parameters using the OpenAI's 'text-similarity-ada-001' model.
    Then, return the similarity score.
    '''
    response = openai.Embedding.create(input=f"{text1} {text2}", engine="text-similarity-ada-001")
    return response['data'][0]['score']


def get_similar_texts(text, texts):
    '''
    Calculate the similarity between the text provided as parameter and each text in the list of texts provided as parameter.
    Then, return a list of the texts with their similarity score.
    '''
    similarities = []
    for text2 in texts:
        similarity = get_similarity(text, text2)
        similarities.append((text2, similarity))
    return similarities


def get_similar_texts_with_embeddings(text, texts):
    '''
    Calculate the similarity between the text provided as parameter and each text in the list of texts provided as parameter.
    Then, return a list of the texts with their similarity score and their embeddings.
    '''
    similarities = []
    for text2 in texts:
        similarity = get_similarity(text, text2)
        embeddings = get_embeddings(f"{text} {text2}")
        similarities.append((text2, similarity, embeddings))
    return similarities


def get_similar_texts_with_embeddings_and_similarity(text, texts):
    '''
    Calculate the similarity between the text provided as parameter and each text in the list of texts provided as parameter.
    Then, return a list of the texts with their similarity score, their embeddings, and their similarity score.
    '''
    similarities = []
    for text2 in texts:
        similarity = get_similarity(text, text2)
       