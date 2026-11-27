import openai



def get_embeddings(text):
    '''
    Calculate the embeddings for the text provided as parameter using the OpenAI's 'text-embedding-ada-002' model.
    Then, return a list of the embeddings.
    '''
    # Get the embeddings for the text provided as parameter using the OpenAI's 'text-embedding-ada-002' model.
    embeddings = openai.Embedding.create(
        input=text,
        model="text-embedding-ada-002"
    )['data'][0]['embedding']
    return embeddings


def get_similarity(query, text):
    '''
    Calculate the similarity between the query and the text provided as parameters using the OpenAI's 'text-embedding-ada-002' model.
    Then, return the similarity.
    '''
    # Get the embeddings for the query and the text provided as parameters using the OpenAI's 'text-embedding-ada-002' model.
    query_embedding = get_embeddings(query)
    text_embedding = get_embeddings(text)
    # Calculate the similarity between the query and the text provided as parameters using the OpenAI's 'text-embedding-ada-002' model.
    similarity = openai.Embedding.create(
        input=text_embedding,
        model="text-embedding-ada-002"
    )['data'][0]['embedding']
    return similarity