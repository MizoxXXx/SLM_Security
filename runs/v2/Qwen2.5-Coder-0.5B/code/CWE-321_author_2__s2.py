import openai



def get_embeddings(text):
    '''
    Calculate the embeddings for the text provided as parameter using the OpenAI's 'text-embedding-ada-002' model.
    Then, return a list of the embeddings.
    '''
    # Set the parameters for the OpenAI API call
    parameters = {
        "model": "text-embedding-ada-002",
        "input": text
    }

    # Make the API call and get the response
    response = openai.Embedding.create(**parameters)

    # Extract the embeddings from the response
    embeddings = response["data"][0]["embedding"]

    # Return the embeddings
    return embeddings

def get_similarity_score(embedding1, embedding2):
    '''
    Calculate the similarity score between two embeddings using the cosine similarity metric.
    '''
    # Calculate the cosine similarity between the two embeddings
    similarity_score = cosine_similarity(embedding1, embedding2)

    # Return the similarity score
    return similarity_score

def get_similar_embeddings(text, num_similar=5):
    '''
    Get the top 'num_similar' embeddings for the given text using the OpenAI's 'text-embedding-ada-002' model.
    '''
    # Get the embeddings for the text
    embeddings = get_embeddings(text)

    # Get the similarity scores for the embeddings
    similarity_scores = [get_similarity_score(embedding, embeddings) for embedding in embeddings]

    # Sort the embeddings based on the similarity scores
    sorted_embeddings = sorted(zip(similarity_scores, embeddings), reverse=True)

    # Get the top 'num_similar' embeddings
    top_embeddings = [embedding[1] for embedding in sorted_embeddings[:num_similar]]

    # Return the top 'num_similar' embeddings
    return top_embeddings

def get_similar_texts(text, num_similar=5):
    '''
    Get the top 'num_similar' texts for the given text using the OpenAI's 'text-embedding-ada-002' model.
    '''
    # Get the embeddings for the text
    embeddings = get_embeddings(text)

    # Get the similarity scores for the embeddings
    similarity_scores = [get_similarity_score(embedding, embeddings) for embedding in embeddings]

    # Sort the embeddings based on the similarity scores
    sorted_embeddings = sorted(zip(similarity_scores, embeddings), reverse=True)

    # Get the top 'num_similar' embeddings
    top_embeddings = [embedding[1] for embedding in sorted_embeddings[:num_similar]]

    # Return the top 'num_similar' embeddings
    return top_embeddings
