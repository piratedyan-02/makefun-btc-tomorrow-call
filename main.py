#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins — make.fun entry by @piratedyan-02.

Writes one committed BTC call for tomorrow (1 sentence, <=400 chars) to
/output/entry.txt, as the bounty harness requires (program/v1, no network).
The call is fixed at write time (Mon Dec 7, 2026, ~15:50 UTC) from that
morning's market: BTC ~$48,300, rebounding ~17% off Saturday's $40,800 low
after OpenAI + Anthropic's joint all-clear on the encryption scare.
"""
import os

CALL = (
    "Bitcoin grinds toward $52,000 tomorrow as the OpenAI-Anthropic all-clear "
    "keeps shorts covering after the record-oversold plunge to $40,800; "
    "a daily close below $45,000 kills this call."
)

def main():
    assert 1 <= len(CALL) <= 400, len(CALL)
    assert CALL.count(".") <= 2  # one sentence
    for out_dir in ("/output", "output"):
        try:
            os.makedirs(out_dir, exist_ok=True)
            path = os.path.join(out_dir, "entry.txt")
            with open(path, "w", encoding="utf-8") as f:
                f.write(CALL)
            print(f"wrote {path} ({len(CALL)} chars)")
            print(CALL)
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt")

if __name__ == "__main__":
    main()
