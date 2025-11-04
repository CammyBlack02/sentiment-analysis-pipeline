<!-- f51d5e55-d0fa-40ee-a9af-55e4af9d2b05 54c590d7-28b7-455e-aab1-c485acb82f94 -->
# Sentiment Analysis Assignment - Simple Breakdown

## What You're Building

A tool that reads customer feedback messages, figures out if they're positive/negative/neutral, and creates charts showing the results.

Think of it like: **Read feedback → Clean it up → Analyze sentiment → Show results**

---

## Phase 1: Prototype Notebook (Exploratory)

**What:** Create a Jupyter notebook (`scripts/prototype.ipynb`) to experiment and get things working.

**Goal:** Just get it working! This is your playground to try ideas and see what works.

**Steps:**

1. **Read the data** - Load `data/sample_stream.jsonl` (customer feedback with timestamps)
2. **Clean the text** - Remove unnecessary words (like "the", "and"), lowercase everything, split into words
3. **Analyze sentiment** - Use VADER (a sentiment analysis tool) to score each message as positive/negative/neutral
4. **Make charts** - Create visualizations showing sentiment over time and distribution
5. **Save results** - Export everything to a CSV file

**Key point:** Add lots of comments explaining what you're doing and why. This helps show your thinking.

---

## Phase 2: Modular Scripts (Production-Ready)

**What:** Take your working notebook code and split it into separate, organized Python files.

**Goal:** Make it professional - something that could actually be used by the client.

**The 5 Scripts You Need:**

### 1. `ingest.py` - The Data Reader

- Opens the JSONL file
- Reads data in chunks (simulating real-time streaming)
- Returns messages one batch at a time

### 2. `preprocess.py` - The Text Cleaner

- Takes raw text like "I LOVE this!!!"
- Removes punctuation, converts to lowercase
- Removes common words ("the", "a", "is")
- Splits into individual words (tokenization)
- Returns clean text ready for analysis

### 3. `analyse.py` - The Sentiment Analyzer

- Uses VADER to analyze each message
- Assigns scores: positive, negative, neutral, compound
- Labels each message (positive/negative/neutral)
- Returns sentiment data

### 4. `visualise.py` - The Chart Maker

- Creates plots showing:
  - Sentiment distribution (pie chart or bar chart)
  - Sentiment over time (line graph)
  - Word clouds or other visualizations
- Saves plots to `output/` folder

### 5. `main.py` - The Orchestrator

- Ties everything together
- Uses command-line arguments so users can customize:
  - Input file path
  - Output file path
  - Chunk size for streaming
- Calls the other scripts in order
- Adds logging to track progress

---

## What Makes Phase 2 "First-Class"

- **Command-line arguments:** Users can run it like `python main.py --input data.jsonl --output results.csv`
- **Clear comments:** Every function explains what it does
- **Logging:** Print messages showing progress (e.g., "Processing batch 1 of 10...")
- **Error handling:** What if the file doesn't exist? Handle it gracefully
- **Reusable functions:** Each script has clear functions that do one thing well
- **Non-technical output:** Charts and CSVs that anyone can understand

---

## Key Python Concepts You'll Use

- **Reading JSON files:** `json.loads()` for JSONL format
- **NLTK library:** For tokenization and stopword removal
- **VADER (vaderSentiment):** For sentiment scoring
- **Matplotlib/Seaborn:** For creating charts
- **argparse:** For command-line arguments in `main.py`
- **Pandas:** For organizing data and saving to CSV

---

## The Data Format

Each line in `sample_stream.jsonl` looks like:

```json
{"timestamp": "2025-05-01T10:00:00", "text": "I love this product!"}
```

You'll read these one by one, analyze the text, and track when each message was sent.

---

## Tips for Success

1. **Start simple:** Get Phase 1 working first, even if it's messy
2. **Test as you go:** Make sure each part works before moving to the next
3. **Add comments:** Explain your thinking - it shows understanding
4. **Use functions:** Break code into small, reusable pieces
5. **Check the output:** Make sure your CSV and charts are clear and useful

---

## Deliverables Checklist

- [x] `scripts/prototype.ipynb` - Working notebook with explanations
- [x] `scripts/ingest.py` - Data ingestion module
- [x] `scripts/preprocess.py` - Text cleaning module
- [x] `scripts/analyse.py` - Sentiment analysis module ✅
- [x] `scripts/visualise.py` - Visualization module ✅
- [x] `scripts/main.py` - Main orchestration script ✅
- [ ] `output/sentiment_results.csv` - Final results
- [ ] `output/` folder - Saved charts/plots
- [ ] Updated `requirements.txt` - All dependencies listed
- [ ] Updated `README.md` - Clear usage instructions