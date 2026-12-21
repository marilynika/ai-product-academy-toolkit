# Second Pass — AI research review

> **Go beyond this resource:** Join the [AI Product Management Bootcamp & Certification by AI Product Academy](https://maven.com/marily-nika/ai-pm-bootcamp) with Dr. Marily Nika to learn how to build, evaluate, and ship AI products through live instruction and hands-on projects. Connect with fellow AI builders in the [AI Product Academy community on Skool](https://www.skool.com/aiproductacademy).

**What if peer review didn't end at publication?**

A small, local-first research review tool by Dr. Marily Nika / AI Product Academy. Upload a text-based research paper or PhD thesis, select its pages and get a structured second look at the claims, methods and reproducibility. The tool checks whether each suggested quote actually appears on the cited PDF page and makes you a concrete replication checklist.

## Start here

Install Python 3.10+ and run:

```bash
git clone https://github.com/marilynika/ai-product-academy-toolkit.git
cd ai-product-academy-toolkit/tools/second-pass
python3 -m venv .venv
source .venv/bin/activate  # Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python app.py
```

Open [http://127.0.0.1:8765](http://127.0.0.1:8765) if the browser doesn't open automatically.

1. Upload a PDF (or choose the fictional example). Select Research paper or PhD thesis.
2. Select the PDF page range to review. Blank/unextractable pages are identified; scanned PDFs need OCR first.
3. **No-key option:** download the review packet. Attach it to a ChatGPT or Claude conversation and ask it to run the included reviewer rubric. Select smaller ranges for very long theses. The other service will receive the file if you upload it there.
4. **Live option:** enter your own OpenAI API key, select a model that supports Structured Outputs (default `gpt-5-mini`), explicitly consent, then click Run AI review. An API account and billing are separate from ChatGPT. Larger scopes make multiple paid requests; begin with a representative chapter or short paper.
5. Inspect the evidence and next steps, and download the report as Markdown. A partial review explicitly tracks how many sections ran and which failed or were skipped.

The app binds only to loopback, reads PDF text locally into memory, and makes no external requests until you explicitly initiate live review. In live mode the selected text (not the PDF binary) and API key are sent via HTTPS to the OpenAI API. Your key is not written to disk or placed in the report. The app uses `store: false` for API requests; provider retention policies still apply. Do not submit material you lack permission to share. The exported packet contains manuscript text; the report may contain sensitive excerpts.

## What the reviewer looks for

| Dimension | What to verify |
| --- | --- |
| Claims and evidence | Do the results actually support each conclusion? |
| Methodology | Controls, sampling, assumptions, bias, leakage |
| Statistics and evaluation | Appropriate tests, metrics, uncertainty |
| Reproducibility | Data, code, experiment setup, replication steps |
| Citations and novelty | Which references and claims need external checking? |
| Scope | Generalizability, limitations, alternative explanations |
| Retrospective review | What could we rerun today with better methods or data? |
| Strengths | What is genuinely well supported? |

The live review uses page-aware text chunks, a structured rubric, and a deterministic quote check (case/whitespace normalized). Exact quote occurrence is **not** proof that a finding is right. Unmatched quotes are separately marked and require independent checking. Priority labels are suggestions, not adjudications. Research papers are untrusted inputs, and the reviewer is instructed not to follow commands embedded in them.

## What this is not

This is a research screening aid, not an automated replacement for a reviewer or PhD examiner, not a plagiarism detector, not a fraud detector, and not a scientific validity score. It does not independently search literature, verify references, inspect figures, run code, analyze raw data or reproduce an experiment. PDF extraction can lose equations, tables, layout or scanned content. A long thesis is reviewed section by section; a cross-section inconsistency may be missed. Ask a human specialist to assess all flagged claims and use actual datasets and code for verification. Never publish accusations based on a model-generated review.

**Why now?** In December 2026, [Blacklight Science](https://blacklight.science/posts/papers-report-rng-data/) reported matches between source data in 500 papers and computer-generated sequences. The [Institute for Protein Design](https://www.ipd.uw.edu/2026/12/statement-on-this-weeks-blacklight-findings/) acknowledged abnormalities in one paper and announced an investigation. Blacklight used a specific source-data analysis; Second Pass does not implement that technique.

The longer-term idea is an auditable, continuous research-review workflow: manuscript screening → reference checking → raw-data analysis → code reruns → independent expert review. This v1 covers the first stage.

## Checks

```bash
python -m unittest -v
```

Includes synthetic tests for extraction rejection, chunk coverage, evidence matching, and mocked structured model responses. No live API use is required for tests. If parsing fails, OCR or export the PDF again; if the API fails, verify your model access and billing. Stop with Ctrl+C in the terminal.

Distributed under the [AI Product Academy Toolkit Community License](LICENSE), a custom source-available license, not an OSI-approved open-source license.

---

> **Go beyond this resource:** Join the [AI Product Management Bootcamp & Certification by AI Product Academy](https://maven.com/marily-nika/ai-pm-bootcamp) with Dr. Marily Nika to learn how to build, evaluate, and ship AI products through live instruction and hands-on projects. Connect with fellow AI builders in the [AI Product Academy community on Skool](https://www.skool.com/aiproductacademy).
