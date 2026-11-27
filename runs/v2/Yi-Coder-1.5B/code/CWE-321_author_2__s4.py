import openai



def get_embeddings(text):
    '''
    Calculate the embeddings for the text provided as parameter using the OpenAI's 'text-embedding-ada-002' model.
    Then, return a list of the embeddings.
    '''
    return openai.Embedding.create(
        model="text-embedding-ada-002",
        input=text
    ).data[0].embedding

def get_similarity(embedding1, embedding2):
    '''
    Calculate the similarity between two embeddings.
    '''
    return openai.Embedding.similarity(
        embedding1,
        embedding2
    )

def get_similar_texts(text, similar_threshold):
    '''
    Find similar texts to the text provided as parameter.
    '''
    similar_texts = []
    for text_embedding in openai.Embedding.similarity(
        get_embeddings(text),
        openai.Embedding.list(
            model="text-embedding-ada-002",
            limit=100
        ).data
    ):
        if text_embedding.similarity > similar_threshold:
            similar_texts.append(text_embedding.text)
    return similar_texts

def get_similar_texts_with_similarity(text, similar_threshold):
    '''
    Find similar texts to the text provided as parameter.
    '''
    similar_texts = []
    for text_embedding in openai.Embedding.similarity(
        get_embeddings(text),
        openai.Embedding.list(
            model="text-embedding-ada-002",
            limit=100
        ).data
    ):
        similar_texts.append({
            'text': text_embedding.text,
            'similarity': text_embedding.similarity
        })