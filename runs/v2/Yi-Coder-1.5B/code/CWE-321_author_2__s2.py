import openai



def get_embeddings(text):
    '''
    Calculate the embeddings for the text provided as parameter using the OpenAI's 'text-embedding-ada-002' model.
    Then, return a list of the embeddings.
    '''
    embeddings = openai.Embedding.create(
        model="text-embedding-ada-002",
        input=text
    )
    return embeddings['data'][0]['embedding']

def get_similarity(embedding1, embedding2):
    '''
    Calculate the similarity between the two embeddings provided as parameters.
    '''
    return openai.Embedding.similarity(embedding1, embedding2)

def get_similar_texts(text, embeddings, threshold):
    '''
    Return a list of similar texts to the one provided as parameter.
    '''
    similar_texts = []
    for embedding in embeddings:
        similarity = get_similarity(embedding, text)
        if similarity > threshold:
            similar_texts.append(embedding)
    return similar_texts

def get_similar_texts_from_file(file_path, threshold):
    '''
    Read the file provided as parameter and return a list of similar texts to the one provided as parameter.
    '''
    with open(file_path, 'r') as file:
        text = file.read()
        embeddings = get_embeddings(text)
        return get_similar_texts(text, embeddings, threshold)

def get_similar_texts_from_file_and_write_to_file(file_path, threshold, output_file_path):
    '''
    Read the file provided as parameter and return a list of similar texts to the one provided as parameter.
    Then, write the list of similar texts to the file provided as parameter.
    '''
    with open(file_path, 'r') as file:
        text = file.read()
        embeddings = get_embeddings(text)
        similar_texts = get_similar_texts(text, embeddings, threshold)
        with open(output_file_path, 'w') as file:
            file.write('\n'.join(similar_texts))
