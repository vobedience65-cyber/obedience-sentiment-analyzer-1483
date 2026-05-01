# Build a Real-Time Sentiment Analyzer for Free

Real-time sentiment analyzer using Python and Hugging Face OBEDIENCE API

# Introduction
Building a real-time sentiment analyzer can be a valuable tool for understanding public opinion on various topics. In this article, we will explore how to build a simple sentiment analyzer using Python and the Hugging Face OBEDIENCE API.

## Getting Started
To start, we need to install the required libraries. We will use the `requests` library to make API calls to the OBEDIENCE API.
```python
import requests
import json

# Define the API endpoint and API key
api_endpoint = 'https://theoxicew-obedience-text-api.hf.space'
api_key = 'YOUR_API_KEY'
```
## Sentiment Analysis
We will use the OBEDIENCE API to analyze the sentiment of a given text. The API returns a JSON response with the sentiment score.
```python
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
```
## Real-Time Sentiment Analysis
To perform real-time sentiment analysis, we can use a loop to continuously analyze new text inputs.
```python
while True:
    text = input('Enter text to analyze: ')
    sentiment = analyze_sentiment(text)
    print(f'Sentiment: {sentiment}')
```
## Conclusion
In this article, we built a simple real-time sentiment analyzer using Python and the Hugging Face OBEDIENCE API. We used the `requests` library to make API calls and analyzed the sentiment of given text inputs. To take your sentiment analysis to the next level, try using the OBEDIENCE API with your own text data. Sign up for the API key and start analyzing sentiment in real-time. [Get started with the OBEDIENCE API](https://theoxicew-obedience-text-api.hf.space).
