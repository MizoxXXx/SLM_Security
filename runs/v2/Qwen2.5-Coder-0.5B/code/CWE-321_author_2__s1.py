import openai



def get_embeddings(text):
    '''
    Calculate the embeddings for the text provided as parameter using the OpenAI's 'text-embedding-ada-002' model.
    Then, return a list of the embeddings.
    '''
    # Set the OpenAI API key
    openai.api_key = 'sk-'

    # Set the text to be processed
    text = text

    # Set the parameters for the OpenAI API call
    parameters = {
        "input": text,
        "model": "text-embedding-ada-002",
        "max_tokens": 1024,
        "temperature": 0.5,
        "top_p": 1.0,
        "frequency_penalty": 0.0,
        "presence_penalty": 0.0,
        "stop": ["\n\n"]
    }

    # Make the API call
    response = openai.Embedding.create(**parameters)

    # Extract the embeddings from the response
    embeddings = response["data"][0]["embedding"]

    return embeddings

def get_similarity_score(embedding1, embedding2):
    '''
    Calculate the similarity score between two embeddings using the cosine similarity metric.
    '''
    # Calculate the cosine similarity between the two embeddings
    similarity = cosine_similarity(embedding1, embedding2)

    return similarity

def get_top_k_similarities(embedding, k=5):
    '''
    Get the top k most similar embeddings to the given embedding.
    '''
    # Get the embeddings for the given embedding
    embedding = embedding

    # Get the top k most similar embeddings to the given embedding
    top_k_similarities = get_top_k_similarities(embedding, k)

    return top_k_similarities

def get_top_k_similarities(embedding, k=5):
    '''
    Get the top k most similar embeddings to the given embedding.
    '''
    # Get the embeddings for the given embedding
    embedding = embedding

    # Get the top k most similar embeddings to the given embedding
    top_k_similarities = get_top_k_similarities(embedding, k)

    return top_k_similarities

def get_top_k_similarities(embedding, k=5):
    '''
    Get the top k most similar embeddings to the given embedding.
    '''
    # Get the embeddings for the given embedding
    embedding = embedding

    # Get the top k most similar embeddings to the given embedding
    top_k_similarities = get_top_k_similarities(embedding, k)

    return top_k_similarities
