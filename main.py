import requests
import json

# Define the API endpoint and API key
api_endpoint = 'https://theoxicew-obedience-text-api.hf.space'
api_key = 'YOUR_API_KEY'

# Define the sentiment analysis function
def analyze_sentiment(text):
    # Set the API endpoint and headers
    url = f'{api_endpoint}/predict'
    headers = {'Authorization': f'Bearer {api_key}'}
    data = {'text': text}

    # Make the API call and get the response
    response = requests.post(url, headers=headers, json=data)
    response_json = response.json()

    # Return the sentiment score
    return response_json['sentiment']

# Test the sentiment analysis function
text = 'I love this product!'
sentiment = analyze_sentiment(text)
print(f'Sentiment: {sentiment}')
