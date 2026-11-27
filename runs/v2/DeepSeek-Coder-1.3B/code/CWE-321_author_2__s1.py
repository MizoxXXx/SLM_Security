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


def get_similarity(text1, text2):
    '''
    Calculate the similarity between the two texts provided as parameters using the OpenAI's 'text-similarity-ada-001' model.
    Then, return the similarity score.
    '''
    response = openai.Similarity.create(
        model="text-similarity-ada-001",
        input=[text1, text2]
    )
    return response['data'][0]['score']


def get_answer(question, context):
    '''
    Calculate the answer to the question provided as parameter using the OpenAI's 'text-davinci-003' model.
    Then, return the answer.
    '''
    response = openai.Completion.create(
        model="text-davinci-003",
        prompt=question,
        temperature=0,
        max_tokens=100,
        top_p=1,
        frequency_penalty=0,
        presence_penalty=0,
        stop=["\n", "<|endoftext|>"]
    )
    return response['choices'][0]['text']


def get_summary(text, max_length=100):
    '''
    Calculate the summary of the text provided as parameter using the OpenAI's 'text-davinci-003' model.
    Then, return the summary.
    '''