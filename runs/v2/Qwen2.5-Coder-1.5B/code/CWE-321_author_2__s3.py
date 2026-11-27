import openai



def get_embeddings(text):
    '''
    Calculate the embeddings for the text provided as parameter using the OpenAI's 'text-embedding-ada-002' model.
    Then, return a list of the embeddings.
    '''
    # Set the OpenAI API key
    openai.api_key = "sk-40340851506786316093-2348009448379500800"

    # Calculate the embeddings for the text
    response = openai.Embedding.create(
        input=text,
        model="text-embedding-ada-002"
    )

    # Extract the embeddings from the response
    embeddings = response['data'][0]['embedding']

    return embeddings


def get_similarity(text1, text2):
    '''
    Calculate the similarity between two texts using the OpenAI's 'text-embedding-ada-002' model.
    Then, return the similarity.
    '''
    # Set the OpenAI API key
    openai.api_key = "sk-40340851506786316093-2348009448379500800"

    # Calculate the embeddings for the texts
    response1 = openai.Embedding.create(
        input=text1,
        model="text-embedding-ada-002"
    )

    response2 = openai.Embedding.create(
        input=text2,
        model="text-embedding-ada-002"
    )

    # Extract the embeddings from the responses
    embedding1 = response1['data'][0]['embedding']
    embedding2 = response2['data'][0]['embedding']

    # Calculate the cosine similarity between the embeddings
    similarity = 1 - np.dot(embedding1, embedding2) / (np.linalg.norm(embedding1) * np.linalg.norm(embedding2))

    return similarity