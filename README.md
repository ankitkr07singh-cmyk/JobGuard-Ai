**# JobGuard AI — Fraudulent Job & Internship Detector

An AI-powered recruitment fraud detection and risk-assessment project built for **AI BuildFest 2026 – Round 2** (*Track 01: AI for Trust & Security — Own Your AI: Train a Model That Solves a Real Problem*).

Using **Adaption**, this project creates the `job_posting_fraud_eval` instruction dataset via **Adaptive Data (`client.datasets.invent`)**, trains and optimizes a model with **AutoScientist**, and exports the dataset (`dataset.csv`) and trained adapter (`adapter.tar.gz`) so you retain ownership of your data and model weights.

---

## Overview

Students and job seekers frequently encounter fake job listings and fraudulent internships that request upfront registration, training, or security fees, route candidates to messaging apps like Telegram or WhatsApp, promise unrealistic pay with zero experience, or ask for sensitive personal and financial details.

This project builds a trained AI workflow that evaluates job and internship postings and outputs:
- **Risk Level**: `low risk`, `medium risk`, or `high risk`
- **Risk Score**: A numeric score from `0` to `100`
- **Matched Red Flags**: Specific scam indicators identified in the listing
- **Actionable Explanations**: Clear guidance to help applicants verify opportunities safely before applying

---

## Adaption Workflow

1. **Dataset Generation (`client.datasets.invent`)**: Created `job_posting_fraud_eval` as an `instruction_dataset` (`1,000` base rows) across `career_workplace` (`career_workplace.job_search`) and `technology` (`technology.cybersecurity`), covering software engineering, data entry, remote work, marketing, and campus internships.
2. **Quality Check & Export**: Monitored generation completion, reviewed evaluation summary metrics, and exported `dataset.csv`.
3. **Training & Augmentation (`client.autoscientist.create`)**: Ran **AutoScientist** with `4,500` domain augmentation rows, `9,500` general augmentation rows, and a `0.9` target win rate, then downloaded the resulting adapter (`adapter.tar.gz`).

---

## Repository Contents

- `dataset.csv` — Exported dataset from Adaption (`job_posting_fraud_eval`)
- `adapter.tar.gz` — Trained adapter artifact downloaded from AutoScientist
- `README.md` — Project documentation and workflow overview

---

## Disclaimer

This project provides automated fraud-risk indicators to assist applicants in spotting common recruitment scams. Always verify job and internship offers through official company career channels before sharing personal documents or making any payment.**
