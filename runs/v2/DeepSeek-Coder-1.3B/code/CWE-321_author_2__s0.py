import openai



def get_embeddings(text):
    '''
    Calculate the embeddings for the text provided as parameter using the OpenAI's 'text-embedding-ada-002' model.
    Then, return a list of the embeddings.
    '''
    response = openai.Embedding.create(
        input=text,
        model="text-embedding-ada-002"
    )
    return response['data'][0]['embedding']


def get_similarity(text1, text2):
    '''
    Calculate the similarity between the two texts provided as parameter using the OpenAI's 'text-similarity-ada-001' model.
    Then, return the similarity score.
    '''
    response = openai.Embedding.create(
        input=f"{text1} {text2}",
        model="text-similarity-ada-001"
    )
    return response['data'][0]['score']


def get_similarity_embeddings(text1, text2):
    '''
    Calculate the similarity between the two texts provided as parameter using the OpenAI's 'text-similarity-ada-001' model.
    Then, return the similarity score and the embeddings.
    '''
    response = openai.Embedding.create(
        input=f"{text1} {text2}",
        model="text-similarity-ada-001"
    )
    return response['data'][0]['score'], response['data'][0]['embedding']


def get_similarity_embeddings_with_context(text1, text2, context):
    '''
    Calculate the similarity between the two texts provided as parameter using the OpenAI's 'text-similarity-ada-001' model.
    Then, return the similarity score and the embeddings.
    '''
    response = openai.Embedding.create(
        input=f"{text1} {text2} {context}",
        model="text-similarity-ada-001"
    )
    return response['data'][0]['score'], response['data'][0]['embedding']

