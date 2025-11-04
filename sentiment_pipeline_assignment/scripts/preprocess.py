# Cleans the text from the dataframe by removing stopwords and punctuation.
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
import re



# Get the base set of stopwords
stopWords = set(stopwords.words('english'))

# Remove words that are important for sentiment analysis
sentiment_words = {
    'not', 'no', 'nor', 'neither', 'never', 'none', 'nobody', 'nothing', 'nowhere',
    'very', 'really', 'quite', 'rather', 'pretty', 'extremely', 'absolutely',
    'good', 'bad', 'great', 'terrible', 'awesome', 'awful', 'excellent', 'horrible'
}
stopWords = stopWords - sentiment_words #Remove the sentiment words from the base set of stopwords.

def clean_text(text): 
    # Convert to lowercase
    text = text.lower()
    # Remove punctuation
    text = re.sub(r'[^a-zA-Z\s]', '', text)
    # Split into words (used split instead of word_tokenize to avoid errors)
    words = word_tokenize(text)
    # Remove stopwords
    cleaned_words = [word for word in words if word not in stopWords]
    # Join back together
    return ' '.join(cleaned_words)

def cleanedDataFrame(df):
    # Apply cleaning to all text messages
    df['cleaned_text'] = df['text'].apply(clean_text)
    return df
