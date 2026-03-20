# Setup Guide

This guide provides step-by-step instructions for setting up and running the offline customer support chatbot evaluation project.

## Prerequisites

- Python 3.8 or higher
- At least 4GB of RAM
- 5GB of free disk space (for Ollama and model)
- Internet connection (for initial setup only)

## Step 1: Install Ollama

### macOS

```bash
curl -fsSL https://ollama.com/install.sh | sh
```

Or download directly from [ollama.com](https://ollama.com/download)

### Linux

```bash
curl -fsSL https://ollama.com/install.sh | sh
```

### Windows

Download the installer from [ollama.com/download](https://ollama.com/download) and run it.

### Verify Installation

```bash
ollama --version
```

## Step 2: Pull the Llama 3.2 Model

Once Ollama is installed, download the llama3.2:3b model:

```bash
ollama pull llama3.2:3b
```

This will download approximately 2GB of model data. The download time depends on your internet connection.

### Verify Model Installation

```bash
ollama list
```

You should see `llama3.2:3b` in the list of available models.

## Step 3: Start Ollama Server

The Ollama server must be running for the chatbot to work.

### macOS/Linux

```bash
ollama serve
```

### Windows

Ollama typically runs as a background service after installation. If not, run:

```bash
ollama serve
```

**Note:** Keep this terminal window open while running the chatbot. The server runs on `http://localhost:11434` by default.

## Step 4: Install Python Dependencies

The project uses only standard Python libraries plus `requests`.

### Check Python Version

```bash
python3 --version
```

### Install Required Package

```bash
pip3 install requests
```

Or using a virtual environment (recommended):

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# macOS/Linux:
source venv/bin/activate
# Windows:
venv\Scripts\activate

# Install dependencies
pip install requests
```

## Step 5: Verify Project Structure

Ensure your project directory has the following structure:

```
project/
├── chatbot.py
├── README.md
├── setup.md
├── report.md
├── prompts/
│   ├── zero_shot_template.txt
│   └── one_shot_template.txt
└── eval/
    └── results.md (will be created/updated by script)
```

## Step 6: Run the Chatbot

Navigate to the project directory and run:

```bash
python3 chatbot.py
```

### Expected Output

The script will:
1. Load prompt templates from the `prompts/` directory
2. Process 20 customer queries through both Zero-Shot and One-Shot methods
3. Display progress: "Processing Query 1...", "Processing Query 2...", etc.
4. Save results to `eval/results.md`
5. Display completion message

### Runtime

The script processes 40 total requests (20 queries × 2 methods). Expected runtime:
- **Approximate time:** 3-5 minutes
- Time varies based on CPU performance

### Troubleshooting

**Error: "Connection refused"**
- Ensure Ollama server is running (`ollama serve`)
- Verify the server is accessible at `http://localhost:11434`

**Error: "Model not found"**
- Confirm the model is installed: `ollama list`
- Re-pull the model: `ollama pull llama3.2:3b`

**Error: "No module named 'requests'"**
- Install the requests library: `pip3 install requests`

**Slow Performance**
- The llama3.2:3b model requires significant CPU resources
- Close other applications to free up memory
- Consider using a more powerful machine or GPU acceleration if available

## Step 7: Review Results

After execution completes, review the generated evaluation:

```bash
cat eval/results.md
```

Or open `eval/results.md` in your preferred text editor or markdown viewer.

## Step 8: Manual Scoring

The generated results file includes placeholder scores. To complete the evaluation:

1. Open `eval/results.md`
2. Review each response carefully
3. Assign scores (1-5) for Relevance, Coherence, and Helpfulness
4. Replace the placeholder scores with your assessments
5. Calculate average scores for each method
6. Compare Zero-Shot vs One-Shot performance

## Optional: Modify Queries or Prompts

### Customize Queries

Edit `chatbot.py` and modify the `queries` list (around line 35) to test different customer scenarios.

### Adjust Prompt Templates

Edit the template files:
- `prompts/zero_shot_template.txt` - Modify the zero-shot prompt structure
- `prompts/one_shot_template.txt` - Change the example or add more details

After making changes, re-run:

```bash
python3 chatbot.py
```

## System Requirements Summary

- **OS:** macOS, Linux, or Windows
- **Python:** 3.8+
- **RAM:** 4GB minimum, 8GB recommended
- **Storage:** 5GB free space
- **Network:** Required for initial setup only

## Additional Resources

- Ollama Documentation: [https://github.com/ollama/ollama](https://github.com/ollama/ollama)
- Llama 3.2 Model Info: [https://ollama.com/library/llama3.2](https://ollama.com/library/llama3.2)
- Python Requests Library: [https://docs.python-requests.org/](https://docs.python-requests.org/)

## Support

For issues specific to:
- **Ollama installation:** See [Ollama GitHub Issues](https://github.com/ollama/ollama/issues)
- **Python setup:** See [Python documentation](https://docs.python.org/3/)
- **This project:** Review the troubleshooting section above
