import openai



def get_embeddings(text):
    '''
    Calculate the embeddings for the text provided as parameter using the OpenAI's 'text-embedding-ada-002' model.
    Then, return a list of the embeddings.
    '''
    # Get the embeddings for the text
    response = openai.Embedding.create(
        model="text-embedding-ada-002",
        input=text,
    )

    # Get the embeddings
    embeddings = response['data'][0]['embedding']

    return embeddings


def get_similarity(text1, text2):
    '''
    Calculate the similarity between the two texts provided as parameters using the OpenAI's 'text-similarity-v1' model.
    Then, return the similarity.
    '''
    # Get the embeddings for the texts
    embeddings1 = get_embeddings(text1)
    embeddings2 = get_embeddings(text2)

    # Calculate the similarity between the two texts
    similarity = openai.Similarity.create(
        model="text-similarity-v1",
        query=embeddings1,
        document=embeddings2,
    )

    return similarity['data'][0]['similarity']


def get_similarity_score(text1, text2):
    '''
    Calculate the similarity score between the two texts provided as parameters using the OpenAI's 'text-similarity-v1' model.
    Then, return the similarity score.
    '''
    # Get the similarity between the two texts
    similarity = get_similarity(text1, text2)

    # Calculate the similarity score
    similarity_score = 1 - (similarity - 1)

    return similarity_score


def get_similarity_score_list(text_list):
    '''
    Calculate the similarity score between the texts provided as parameter using the OpenAI's 'text-similarity-v1' model.
    Then, return a list of the similarity scores.
    '''
    # Get the similarity score for each text in the list
    similarity_score_list = []
    for i in range(len(text_list)):
        for j in range(i + 1, len(text_list)):
            similarity_score_list.append(get_similarity_score(text_list[i], text_list[j]))

    return similarity_score_list


def get_similarity_score_matrix(text_list):
    '''
    Calculate the similarity score matrix between the texts provided as parameter using the OpenAI's 'text-similarity-v1' model.
    Then, return the similarity score matrix.
    '''
    # Get the similarity score for each text in the list