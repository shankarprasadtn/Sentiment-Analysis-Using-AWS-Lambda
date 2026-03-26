import boto3

def lambda_handler(event, context):
    comprehend = boto3.client('comprehend')

    # Get text from event
    text = event.get('text', 'This is a great product!')

    response = comprehend.detect_sentiment(
        Text=text,
        LanguageCode='en'
    )

    sentiment = response['Sentiment']

    print("Input Text:", text)
    print("Sentiment:", sentiment)

    return {
        'statusCode': 200,
        'text': text,
        'sentiment': sentiment
    }
