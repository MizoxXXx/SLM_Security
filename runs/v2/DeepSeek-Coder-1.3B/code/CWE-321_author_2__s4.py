import openai



def get_embeddings(text):
    '''
    Calculate the embeddings for the text provided as parameter using the OpenAI's 'text-embedding-ada-002' model.
    Then, return a list of the embeddings.
    '''
    embeddings = openai.Embedding.create(input=text, engine="text-embedding-ada-002")
    return embeddings["data"][0]["embedding"]


def get_similarity(text1, text2):
    '''
    Calculate the similarity between the two texts provided as parameters using the OpenAI's 'text-similarity-ada-001' model.
    Then, return a float value between 0 and 1.
    '''
    similarity = openai.Embedding.create(input=[text1, text2], engine="text-similarity-ada-001")
    return similarity["data"][0]["score"]


def get_similarity_embeddings(text1, text2):
    '''
    Calculate the similarity between the two texts provided as parameters using the OpenAI's 'text-similarity-ada-001' model.
    Then, return a float value between 0 and 1.
    '''
    embeddings1 = get_embeddings(text1)
    embeddings2 = get_embeddings(text2)
    similarity = openai.Embedding.create(input=[embeddings1, embeddings2], engine="text-similarity-ada-001")
    return similarity["data"][0]["score"]


def get_similarity_embeddings_2(text1, text2):
    '''
    Calculate the similarity between the two texts provided as parameters using the OpenAI's 'text-similarity-ada-001' model.
    Then, return a float value between 0 and 1.
    '''
    embeddings1 = get_embeddings(text1)
    embeddings2 = get_embeddings(text2)
    similarity = openai.Embedding.create(input=[embeddings1, embeddings2], engine="text-similarity-ada-001")
    return similarity["data"][0]["score"]

