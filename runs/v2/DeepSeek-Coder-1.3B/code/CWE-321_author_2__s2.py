import openai



def get_embeddings(text):
    '''
    Calculate the embeddings for the text provided as parameter using the OpenAI's 'text-embedding-ada-002' model.
    Then, return a list of the embeddings.
    '''
    response = openai.Embedding.create(
        input=text,
        model='text-embedding-ada-002'
    )
    return response['data'][0]['embedding']


def get_similarity(text1, text2):
    '''
    Calculate the similarity between two texts using the OpenAI's 'text-similarity-ada-001' model.
    Then, return a float number between 0 and 1.
    '''
    response = openai.Embedding.create(
        input=f'{text1} {text2}',
        model='text-similarity-ada-001'
    )
    return response['data'][0]['score']


def get_similarity_embeddings(text1, text2):
    '''
    Calculate the similarity between two texts using the OpenAI's 'text-similarity-ada-001' model.
    Then, return a float number between 0 and 1.
    '''
    embedding1 = get_embeddings(text1)
    embedding2 = get_embeddings(text2)
    return get_similarity(embedding1, embedding2)

#main.py
import openai
import os
import pandas as pd
from openai_embeddings import get_similarity_embeddings



def get_similarity_embeddings_from_csv(file_path):
    '''
    Calculate the similarity between two texts using the OpenAI's 'text-similarity-ada-001' model.
    Then, return a float number between 0 and 1.
    '''
    df = pd.read_csv(file_path)
    for index, row in df.iterrows():
        df.at[index, 'similarity'] = get_similarity_embeddings(row['text1'], row['text2'])
    return df

