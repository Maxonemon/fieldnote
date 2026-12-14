# Roadmap: 15 mornings, 2 hours each

## The project

**Fieldnote: multimodal RAG for company research.**
An analyst asks a question about a public company. The answer may be in the quarterly report text,
in a chart in the earnings slides, or in what the CFO said on the earnings call.
A text-only RAG system cannot see the chart or hear the call. Fieldnote can, and it proves it with numbers.

**Data (all public, already chosen):** 3 companies (American Express, Travelers, Danaher), same quarter of 2020 for each:
- the earnings slides (PDF, full of charts)
- the 10-Q quarterly report (PDF, text and tables)
- the earnings call recording (audio)

`python download_data.py` gets all 9 files. Sources: data/SOURCES.md.

## How we work

- **Keep it simple (KISS).** Small files, plain Python, no extra tools until we need them.
- **You build, Claude guides.** Each day Claude gives one small target and explains it. You write the code (use AI help when you need it, but you must understand every line). Claude reviews it.
- You run it on your PC and paste errors or results in the chat.
- End every session with a commit: `day N: what you did`.

## Ship gate (from the build guide)

- [ ] 40-question eval set, 15 answerable only from a chart, a slide image, or the call audio
- [ ] Beat a caption-only baseline on those 15, shown in a table
- [ ] Every answer cites the page or slide number with a cropped image (or the call timestamp)
- [ ] p95 latency under 6 s at k = 20

---

### Week 1: data and eval first (no AI models needed)

- [ ] **Day 1 — Setup + look at the data**
  - Repo, data list and download script are ready (done by Claude). Run the 6 setup commands in the README.
  - Open the 3 slide decks and skim one 10-Q. Listen to 5 minutes of one call. Note 5 charts that hold a number you could ask about.
  - Done when: 9 files in `data/`, and your 5 notes in `notes.md`, committed.

- [ ] **Day 2 — Read PDFs: text**
  - You write: a `Chunk` data class (id, modality, source, text, page) and a function that turns one PDF into text chunks, one or more per page.
  - Done when: a test passes on a small PDF you make in the test, and the real reports give a chunk count you can explain.

- [ ] **Day 3 — Read PDFs: pages and charts**
  - You write: render each page to PNG, then find chart areas on a page and save them as cropped images.
  - Done when: you open the crops folder and most charts from the decks are there. Write down one case where it failed.

- [ ] **Day 4 — Write the eval set (most important day)**
  - You write 40 questions by hand from the 9 files, with the page/slide and the key number of each answer.
  - 15 must be answerable ONLY from a chart, a slide image or the call.
  - You write: a small checker that validates the question file.
  - Done when: the checker says `40/40 questions, 15/15 image-only`.

- [ ] **Day 5 — Metrics**
  - You write: recall@k, MRR, nDCG and p95 as plain Python functions, with tests.
  - Done when: tests pass. You can explain each metric in one sentence.

### Week 2: search (models run on Google Colab, nothing big on your PC)

- [ ] **Day 6 — Audio** — transcribe the 3 calls with Whisper on Colab, cut into timestamped chunks.
- [ ] **Day 7 — Text search** — embed text + transcript chunks, keep the vectors in a simple numpy file, search them (no database: KISS).
- [ ] **Day 8 — Image search** — embed page renders + chart crops with SigLIP, search them with a text question.
- [ ] **Day 9 — Merge the two searches** — run both, merge with Reciprocal Rank Fusion. First eval numbers.
- [ ] **Day 10 — Caption-only baseline** — caption every image, search text only, run the same eval. First comparison table.

### Week 3: answers, speed, ship

- [ ] **Day 11 — Error analysis** — for each missed image-only question, write why it missed. Fix the top cause, re-run.
- [ ] **Day 12 — Reranker** — add a reranker, measure recall gain and latency cost.
- [ ] **Day 13 — Answers with citations** — a vision model answers from the top results and cites page/slide + crop or call timestamp.
- [ ] **Day 14 — Speed + results** — get p95 under 6 s (or explain why not). Write the results table and the recommendation.
- [ ] **Day 15 — Ship** — README with the headline number, a screenshot, pin the repo, LinkedIn post.
