#!/usr/bin/env python3
import os
import requests


def generate_song(prompt: str, vibe: str = "default"):
    base_url = os.environ.get("SUNO_API_BASE_URL", "https://api.suno.ai/v3")
    api_key = os.environ.get("SUNO_API_KEY")
    if not api_key:
        raise SystemExit("SUNO_API_KEY is not set.")
    endpoint = f"{base_url}/songs"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }
    payload = {"prompt": prompt, "vibe": vibe}
    resp = requests.post(endpoint, json=payload, headers=headers)
    resp.raise_for_status()
    return resp.json()


def main():
    prompt = "Polished pop vibe with warm vocal, 92 BPM, A major."
    print(generate_song(prompt, vibe="polished-pop"))


if __name__ == "__main__":
    main()
