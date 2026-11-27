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


def get_similarities(embedding, embeddings_list):
    '''
    Calculate the similarities between the embedding provided as parameter and the embeddings in the list provided as parameter.
    Then, return a list of the similarities.
    '''
    similarities = []
    for embedding in embeddings_list:
        similarity = openai.Embedding.compareEmbeddings(
            embedding1=embedding,
            embedding2=embedding,
            model="text-embedding-ada-002"
        )
        similarities.append(similarity)
    return similarities


def get_most_similar_embedding(embedding, embeddings_list):
    '''
    Calculate the most similar embedding to the embedding provided as parameter.
    Then, return the most similar embedding.
    '''
    similarities = get_similarities(embedding, embeddings_list)
    most_similar_embedding = embeddings_list[similarities.index(max(similarities))]
    return most_similar_embedding