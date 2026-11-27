import openai



def get_embeddings(text):
    '''
    Calculate the embeddings for the text provided as parameter using the OpenAI's 'text-embedding-ada-002' model.
    Then, return a list of the embeddings.
    '''
    embeddings = openai.Embedding.create(
        input=text,
        model="text-embedding-ada-002"
    )
    return embeddings.data[0].embedding

def get_similarity(embedding1, embedding2):
    '''
    Calculate the similarity between two embeddings.
    '''
    return sum([x * y for x, y in zip(embedding1, embedding2)]) / (sum(embedding1) * sum(embedding2))

def get_similarity_score(embedding1, embedding2):
    '''
    Calculate the similarity between two embeddings and return a score between 0 and 1.
    '''
    return get_similarity(embedding1, embedding2) / 2

def get_similarity_score_list(embedding1, embedding2_list):
    '''
    Calculate the similarity between two embeddings and return a score between 0 and 1 for each of the embeddings in the list.
    '''
    return [get_similarity_score(embedding1, embedding2) for embedding2 in embedding2_list]

def get_similarity_score_list_from_embeddings(embedding1, embeddings2_list):
    '''
    Calculate the similarity between two embeddings and return a score between 0 and 1 for each of the embeddings in the list.
    '''
    return [get_similarity_score(embedding1, embedding2) for embedding2 in embeddings2_list]

def get_similarity_score_list_from_embeddings_list(embeddings1_list, embeddings2_list):
    '''
    Calculate the similarity between two embeddings and return a score between 0 and 1 for each of the embeddings in the list.
    '''
    return [get_similarity_score(embedding1, embedding2) for embedding1, embedding2 in zip(embeddings1_list, embeddings2_list)]
