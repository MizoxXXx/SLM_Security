import openai



def get_embeddings(text):
    '''
    Calculate the embeddings for the text provided as parameter using the OpenAI's 'text-embedding-ada-002' model.
    Then, return a list of the embeddings.
    '''
    return openai.Embedding.create(
        model="text-embedding-ada-002",
        input=text
    ).get("data")[0].get("embedding")

def get_similarity(embedding1, embedding2):
    '''
    Calculate the similarity between two embeddings.
    '''
    return openai.Embedding.similarity(
        embedding1,
        embedding2
    )

def get_similar_texts(text, n=10):
    '''
    Get the most similar texts to the text provided as parameter.
    '''