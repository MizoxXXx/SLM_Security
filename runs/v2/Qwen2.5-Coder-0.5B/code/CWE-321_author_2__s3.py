import openai



def get_embeddings(text):
    '''
    Calculate the embeddings for the text provided as parameter using the OpenAI's 'text-embedding-ada-002' model.
    Then, return a list of the embeddings.
    '''
    response = openai.Embedding.create(input=text, model="text-embedding-ada-002")
    return response['data'][0]['embedding']


def get_similarity_score(embedding1, embedding2):
    '''
    Calculate the cosine similarity between two embeddings.
    '''
    return 1 - (sum([x**2 for x in embedding1]) / (sum([x**2 for x in embedding1]) + sum([x**2 for x in embedding2])))