import openai



def get_embeddings(text):
    '''
    Calculate the embeddings for the text provided as parameter using the OpenAI's 'text-embedding-ada-002' model.
    Then, return a list of the embeddings.
    '''
    # OpenAI's API key
    openai.api_key = "sk-78944280792546766216-3994083554271669167"

    # Calculate the embeddings for the text provided as parameter using the OpenAI's 'text-embedding-ada-002' model
    response = openai.Embedding.create(
        input=text,
        model="text-embedding-ada-002"
    )

    # Return a list of the embeddings
    return response['data'][0]['embedding']