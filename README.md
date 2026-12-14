# Fieldnote

**Multimodal RAG for company research.** Ask a question about a company. Get the answer with
the page or slide it came from, even when the answer is inside a chart or was only said out loud
on the earnings call.

> Status: 🚧 day 1 of 15 — see [ROADMAP.md](ROADMAP.md)

## The problem

An analyst asks: *"How did card spending change in Q3 2020?"*
The number may be in the quarterly report, in a chart in the slides, or in a sentence from the CFO on the call.
A text-only RAG system misses the chart and the call. Fieldnote searches all three, and proves it
with an eval set and a comparison table.

## Data

3 companies (American Express, Travelers, Danaher). For each one, the same quarter of 2020:
earnings slides (charts), the 10-Q report (text), and the earnings call recording (audio).
Sources and licenses: [data/SOURCES.md](data/SOURCES.md).

## Setup (Windows)

```bash
git clone https://github.com/Maxonemon/fieldnote
cd fieldnote
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python download_data.py
```

## Ship gate

- [ ] 40-question eval set, 15 answerable only from a chart or the call audio
- [ ] Beat a caption-only baseline on those 15, shown in a table
- [ ] Every answer cites the page/slide (with a cropped image) or the call timestamp
- [ ] p95 latency under 6 s at k = 20

## Results

_Coming on day 14._
