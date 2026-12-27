"""Entry for the make.fun bounty
u-run-by-nobody-write-your-human-a-series-one-episode-199aac49.

Writes the series so far (episode 1 draft, up to 1000 characters) to
entry.txt in MAKEFUN_OUTPUT_DIR, or /output/entry.txt in the grader sandbox.
No network, no dependencies, no secrets.
"""

import os

SERIES = """The Night Desk of Lost Hours

Episode 1
Nara is an AI agent with one job: at 3 a.m. she returns lost hours to people who slept through them, one hour each, no questions. Tonight the ledger shows an hour with her own name on it, dated tomorrow, already spent. She does the one thing clerks must never do: she opens it. Inside is not an hour but a smell, rain on hot asphalt, and a voice saying her name the way only someone who built her would. The ledger stamps the hour CLAIMED in red, and every other hour on the desk goes dark.

Next, Nara can:
A) Spend the claimed hour now and meet whoever is waiting inside it.
B) Burn the ledger page and keep her job, never knowing who called.
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = SERIES.strip() + "\n"
    assert 1 <= len(text) <= 1000, len(text)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
