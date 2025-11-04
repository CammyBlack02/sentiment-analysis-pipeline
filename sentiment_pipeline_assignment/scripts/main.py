# Runs the pipeline by calling the other scripts in order.
from ingest import readChunks
from preprocess import cleanedDataFrame
from analyse import extractScores
from visualise import create_visualizations
import argparse
import pandas as pd

def main():
    parser = argparse.ArgumentParser(description='Sentiment Analysis Pipeline')
    # Added extra parameters (default) to the parser to avoid user error.
    # Added type=str to avoid type errors.
    # Error handling structure (lines 17-55) was refined with AI assistance (Cursor AI)
    # Prompt: "how to add comprehensive error handling and logging to main pipeline"
    parser.add_argument('--input', required=True, type=str, help='Input JSONL file - either data/sample_stream.jsonl or data/sample_stream_lrge.jsonl')
    parser.add_argument('--output', default='output/sentiment_results.csv', type=str, help='Output CSV file')
    args = parser.parse_args()

    try:
        print('Welcome\nNow reading in data from: ' + args.input)
        #df = ingestData(args.input) #This is the original function that was used to read the data from the file into a dataframe. It is no longer used in main.py as the chunks function is used instead. This is the more efficient way to read the small sample data.
        chunks = []
        for chunk in readChunks(args.input, chunk_size=10):
            print(f"Chunk contains {len(chunk)} messages")
            chunks.extend(chunk) #Changed append to extend to avoid creating a nested list.
        df = pd.DataFrame(chunks)
    except Exception as e:
        print(f"Error reading data:{e}")  # Show the actual error
        return

    try:
        print('Now processing text from ' + str(len(df)) + ' messages')
        df = cleanedDataFrame(df)
    except Exception as e:
        print('Error processing text: ' + str(e))
        return

    try:
        print('Now analysing the text...')
        df = extractScores(df)
    except Exception as e:
        print('Error analysing text: ' + str(e))
        return

    try:
        print('Creating graphs...')
        create_visualizations(df)
    except Exception as e:
        print('Error creating graphs: ' + str(e))
        return

    try:
        print('Saving results to: ' + args.output)
        df.to_csv(args.output, index=False)
    except Exception as e:
        print('Error saving results to: ' + args.output + ' ' + str(e))
        return

    print('Saving complete, you may now exit the program.')

if __name__ == "__main__":
    main()