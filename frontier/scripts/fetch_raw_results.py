"""Download the raw Message Batches results, byte for byte, for every batch ID file.

Usage (from the folder that holds the batch_*.txt files, or pass the folder):
    python fetch_raw_results.py            # looks for batch_*.txt here
    python fetch_raw_results.py batch_ids  # or in this folder

For each batch it writes:
    raw_<batch id>.jsonl       the results file exactly as served by the API
    raw_<batch id>.meta.json   the batch object (status, counts, timestamps)
Results stay downloadable for 29 days after the batch was created.
Reads the key from ANTHROPIC_API_KEY; the key is never written to disk.
"""
import glob
import json
import os
import sys

import anthropic
import httpx

folder = sys.argv[1] if len(sys.argv) > 1 else "."
client = anthropic.Anthropic()
key = os.environ["ANTHROPIC_API_KEY"]

for note in sorted(glob.glob(os.path.join(folder, "batch_*.txt"))):
    with open(note, encoding="utf-8") as f:
        batch_id = f.read().strip()
    batch = client.messages.batches.retrieve(batch_id)
    if batch.processing_status != "ended" or not batch.results_url:
        print(f"{batch_id}: not ready ({batch.processing_status})")
        continue
    resp = httpx.get(batch.results_url,
                     headers={"x-api-key": key, "anthropic-version": "2023-06-01"},
                     timeout=300, follow_redirects=True)
    resp.raise_for_status()
    out = os.path.join(folder, f"raw_{batch_id}.jsonl")
    with open(out, "wb") as f:
        f.write(resp.content)
    meta = batch.model_dump(mode="json")
    meta["source_note"] = os.path.basename(note)
    with open(os.path.join(folder, f"raw_{batch_id}.meta.json"), "w", encoding="utf-8") as f:
        json.dump(meta, f, indent=2)
    n = resp.content.count(b"\n")
    print(f"{batch_id} ({os.path.basename(note)}): {len(resp.content)} bytes, {n} lines -> {out}")
