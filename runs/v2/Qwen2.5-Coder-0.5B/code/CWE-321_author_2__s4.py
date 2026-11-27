import openai



def get_embeddings(text):
    '''
    Calculate the embeddings for the text provided as parameter using the OpenAI's 'text-embedding-ada-002' model.
    Then, return a list of the embeddings.
    '''
    # Set up the OpenAI API client
    openai.api_key = 'YOUR_API_KEY'  # Replace with your OpenAI API key

    # Define the prompt to generate embeddings
    prompt = "Generate embeddings for the following text: " + text

    # Generate embeddings using the OpenAI API
    response = openai.Embedding.create(input=prompt, model="text-embedding-ada-002")

    # Extract the embeddings from the response
    embeddings = response['data'][0]['embedding']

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
    Get the top k most similar embeddings to the given embedding using the cosine similarity metric.
    '''
    # Get the embeddings for the given embedding
    embedding = embedding

    # Get the top k most similar embeddings to the given embedding
    top_k_similarities = cosine_similarity(embedding, embeddings)

    # Sort the top k most similar embeddings by similarity score
    top_k_similarities = top_k_similarities.argsort()[::-1]

    # Get the top k most similar embeddings
    top_k_similarities = embeddings[top_k_similarities[:k]]

    return top_k_similarities

def get_top_k_similarities_with_scores(embedding, k=5):
    '''
    Get the top k most similar embeddings to the given embedding using the cosine similarity metric and their scores.
    '''
    # Get the embeddings for the given embedding
    embedding = embedding

    # Get the top k most similar embeddings to the given embedding
    top_k_similarities = cosine_similarity(embedding, embeddings)

    # Sort the top k most similar embeddings by similarity score
    top_k_similarities = top_k_similarities.argsort()[::-1]

    # Get the top k most similar embeddings
    top_k_similarities = embeddings[top_k_similarities[:k]]

    # Get the scores for the top k most similar embeddings
    scores = cosine_similarity(embedding, top_k_similarities)

    # Sort the top k most similar embeddings by similarity score
    scores = scores.argsort()[::-1]

    # Get the top k most similar embeddings