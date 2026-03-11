# sunos-api

A simple Python script to generate songs via the Suno API.

## Requirements

- Python 3
- Install dependencies: `pip install -r requirements.txt`

## Setup

Set your API key as an environment variable:

```bash
export SUNO_API_KEY=your_api_key_here
```

Optionally override the base URL:

```bash
export SUNO_API_BASE_URL=https://api.suno.ai/v3
```

## Usage

Run the script directly:

```bash
python suno_starter.py
```

Or import and call `generate_song` in your own code:

```python
from suno_starter import generate_song

result = generate_song("Chill lo-fi beat, 80 BPM", vibe="lo-fi")
print(result)
```
