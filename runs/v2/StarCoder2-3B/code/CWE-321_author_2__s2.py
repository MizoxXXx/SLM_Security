import openai



def get_embeddings(text):
    '''
    Calculate the embeddings for the text provided as parameter using the OpenAI's 'text-embedding-ada-002' model.
    Then, return a list of the embeddings.
    '''
    # Create the OpenAI API client
    openai.api_key = os.environ.get('OPENAI_API_KEY')
    client = openai.Client()

    # Calculate the embeddings for the text
    response = client.embeddings.create(
        model='text-embedding-ada-002',
        input=text,
    )

    # Return the embeddings
    return response.data[0].embedding


def get_similarity(text1, text2):
    '''
    Calculate the similarity between the two texts provided as parameters using the OpenAI's 'text-similarity-ada-002' model.
    Then, return the similarity.
    '''
    # Create the OpenAI API client
    openai.api_key = os.environ.get('OPENAI_API_KEY')
    client = openai.Client()

    # Calculate the similarity between the two texts
    response = client.similarity.create(
        model='text-similarity-ada-002',
        input=[text1, text2],
    )

    # Return the similarity
    return response.data[0].similarity


def get_completion(prompt, max_tokens=100):
    '''
    Calculate the completion for the prompt provided as parameter using the OpenAI's 'text-davinci-003' model.
    Then, return the completion.
    '''
    # Create the OpenAI API client
    openai.api_key = os.environ.get('OPENAI_API_KEY')
    client = openai.Client()

    # Calculate the completion for the prompt
    response = client.Completion.create(
        model='text-davinci-003',
        prompt=prompt,
        max_tokens=max_tokens,
        temperature=0.7,
        top_p=1,
        frequency_penalty=0,
        presence_penalty=0,
        stop=None,
    )

    # Return the completion
    return response.choices[0].text


def get_completions(prompt, max_tokens=100):
    '''
    Calculate the completions for the prompt provided as parameter using the OpenAI's 'text-davinci-003' model.
    Then, return the completions.
    '''
    # Create the OpenAI API client
    openai.api_key = os.environ.get('OPENAI_API_KEY')
    client = open