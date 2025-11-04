# Extracts the sentiment scores from the dataframe and returns a dataframe with the sentiment scores.
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

def extractScores(df):
    analyser = SentimentIntensityAnalyzer()
    df['scores'] = df['cleaned_text'].apply(analyser.polarity_scores) #Applies the sentiment intensity analyzer to the cleaned text data frame and returns a dictionary of sentiment scores.
    df['positive'] = df['scores'].apply(lambda x: x['pos']) #Extracts the positive sentiment score from the dictionary.
    df['negative'] = df['scores'].apply(lambda x: x['neg']) #Extracts the negative sentiment score from the dictionary.
    df['neutral'] = df['scores'].apply(lambda x: x['neu']) #Extracts the neutral sentiment score from the dictionary.
    df['compound'] = df['scores'].apply(lambda x: x['compound']) #Extracts the compound sentiment score from the dictionary.
    df['sentiment_label'] = df['compound'].apply(get_sentiment_label)
    return df #Returns the dataframe with the sentiment scores.

def get_sentiment_label(compound_score): #Labels the sentiment score as positive, negative or neutral.
    if compound_score >= 0.05:
        return 'positive'
    elif compound_score <= -0.05:
        return 'negative'
    else:
        return 'neutral'


