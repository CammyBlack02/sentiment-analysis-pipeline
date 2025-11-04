# READ ME

## Description
A sentiment analysis pipeline that processes customer feedback data. The program:
- Ingests data from JSONL files in simulated chunks
- Cleans and preprocesses text (tokenization, stop-word removal)
- Performs sentiment analysis using VADER
- Generates visualizations (pie chart, line graph, histogram)
- Saves results as CSV and PNG files

## Quick start

### 1. Install Dependencies
    pip install -r requirements.txt

### 2. Download NLTK Data (if needed)

    import nltk
    nltk.download(punkt_tab)
    nltk.download(stopwords)

### 3. Basic usage (uses default output location)
python scripts/main.py --input data/sample_stream.jsonl

### 4. Custom output location
python scripts/main.py --input data/sample_stream.jsonl --output output/my_results.csv

### 5. Large dataset
python scripts/main.py --input data/sample_stream_large.jsonl --output output/large_results.csv

## Dependencies

- pandas>=1.3.0
- matplotlib>=3.5.0
- nltk>=3.7.0
- vaderSentiment>=3.3.2


## Expected Outputs

1. CSV File (sentiment_results.csv by default, or specified location):
   - Contains original text, cleaned text, sentiment scores (positive, negative, neutral, compound), and sentiment labels
   - Includes timestamps for temporal analysis

2. Visualization PNG (output/sentiment_analysis.png):
   - Sentiment distribution pie chart
   - Sentiment over time line graph
   - Sentiment score distribution histogram
   - Layout dynamically changes based on dataset size

## Project Structure
- scripts/prototype.ipynb - Phase 1 exploratory notebook
- scripts/ingest.py - Data ingestion module
- scripts/preprocess.py - Text cleaning module
- scripts/analyse.py - Sentiment analysis module
- scripts/visualise.py - Visualization module
- scripts/main.py - Main pipeline
- data/ - JSONL files
- output/ - Generated results and visualizations

## Learning Resources and AI Assistance

### Direct Code Adaptation
- visualise.py (lines 10-17): Subplot2grid layout approach adapted from AI guidance for full-width chart layouts
- main.py (lines 17-55): Error handling patterns refined with AI assistance to improve robustness and user feedback

### Indirect Learning Resources
The following concepts and approaches were learned through AI-assisted discussions and then independently implemented:

- Streaming data processing: Discussed chunked data reading patterns and generator functions
- Sentiment analysis best practices: Learned about VADER thresholds, negation word handling, and sentiment score interpretation
- Matplotlib visualization techniques: Explored different subplot layouts (subplot2grid vs subplots), figure sizing strategies, and dynamic layout based on dataset size
- Python argparse usage: Learned about default parameters, type specifications, and help text formatting
- Error handling patterns: Discussed try/except best practices, user-friendly error messages, and graceful failure handling
- Code documentation standards: Explored commenting conventions, logging best practices, and professional code structure
- Python list methods: Learned about extend() vs append() for flattening nested lists
- File path handling: Discussed relative vs absolute paths and working directory issues
- Generator functions: Understood how generators work for streaming data simulation

### AI-Assisted Learning Sessions
Throughout development, AI assistance (Cursor AI) was used for:
- General guidance on Python modular design and code organization
- Debugging assistance for file path issues and import errors
- Code review and suggestions for improvement throughout development
- Explanations of Python concepts (generators, list methods, matplotlib subplots, argparse)
- Understanding assignment requirements and marking criteria
- Best practices for logging, error handling, and user experience
