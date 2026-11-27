import openai



def get_embeddings(text):
    '''
    Calculate the embeddings for the text provided as parameter using the OpenAI's 'text-embedding-ada-002' model.
    Then, return a list of the embeddings.
    '''
    # Create the OpenAI API client
    openai.api_key = os.environ.get("OPENAI_API_KEY")
    client = openai.Client()

    # Calculate the embeddings
    response = client.Embedding.create(
        input=[text],
        model="text-embedding-ada-002"
    )

    # Return the embeddings
    return response.data


def get_similarity(text1, text2):
    '''
    Calculate the similarity between the two texts provided as parameters using the OpenAI's 'text-similarity-davinci-001' model.
    Then, return the similarity score.
    '''
    # Create the OpenAI API client
    openai.api_key = os.environ.get("OPENAI_API_KEY")
    client = openai.Client()

    # Calculate the similarity
    response = client.Similarity.create(
        query=text1,
        document=text2,
        model="text-similarity-davinci-001"
    )

    # Return the similarity score
    return response.data


def get_completion(prompt, max_tokens=100):
    '''
    Calculate the completion of the prompt provided as parameter using the OpenAI's 'davinci' model.
    Then, return the completion.
    '''
    # Create the OpenAI API client
    openai.api_key = os.environ.get("OPENAI_API_KEY")
    client = openai.Client()

    # Calculate the completion
    response = client.Completion.create(
        prompt=prompt,
        max_tokens=max_tokens,
        model="davinci",
        temperature=0.9,
        top_p=1,
        frequency_penalty=0,
        presence_penalty=0,
        stop=["\n"]
    )

    # Return the completion
    return response.choices[0].text


def get_completions(prompt, max_tokens=100):
    '''
    Calculate the completions of the prompt provided as parameter using the OpenAI's 'davinci' model.
    Then, return the completions.
    '''
    # Create the OpenAI API client
    openai.api_key = os.environ.get("OPENAI_API_KEY")
    client = openai.Client()

    # Calculate the completions