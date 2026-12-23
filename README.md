# CallLens

An Indic speech workstation and telephony stress lab. It transcribes and synthesises speech with Gnani's Indic models, streams live transcription over WebSockets, and benchmarks how speech recognition holds up on noisy phone lines.

<p align="center">
  <img src="docs/assets/banner.svg" width="100%" alt="CallLens banner" />
</p>

![Python](https://img.shields.io/badge/Python-3.12%2B-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-WebSockets-009688?logo=fastapi&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-ready-2496ED?logo=docker&logoColor=white)
[![CI](https://github.com/dragyo7/calllens-stress-lab/actions/workflows/ci.yml/badge.svg)](https://github.com/dragyo7/calllens-stress-lab/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-f59e0b.svg)](LICENSE)

Built for **The Great Indian Internship Challenge by Gnani.ai** (November 2026).

<p align="center">
  <img src="docs/screenshots/dashboard_1440x900.png" width="90%" alt="CallLens dashboard" />
</p>

## Features

| Module | What it does |
|---|---|
| **STT Studio** | Upload audio or record from the mic, pick one of 10 Indic languages and an output format (verbatim, ITN, code-mix) |
| **TTS Studio** | Speak text with 7 Gnani Timbre Indic voices at adjustable speed, with banking and OTP templates |
| **Live Playground** | Streams microphone audio over `/ws/speech` and shows interim transcripts as you talk |
| **Follow-up Desk** | Human-in-the-loop debt-collection workflow on 7 synthetic Hindi / Hinglish call scenarios |
| **Telephony Stress Lab** | Compares Prisma v2.5 and v3.0 under simulated phone-line degradation and noise |

## Benchmark results

360 live evaluations. Phone-line conditions: 300–3400 Hz bandpass and 8 kHz μ-law (`tel`), plus added noise at 10 dB and 0 dB SNR.

**Word error rate on FLEURS Hindi read speech (30 clips per row)**

| Condition | Prisma v2.5 | Prisma v3.0 |
|---|---|---|
| Clean | 8.2% | **6.7%** |
| Phone line | 8.2% | **7.8%** |
| Phone line + 10 dB noise | **11.3%** | 13.0% |
| Phone line + 0 dB noise | **18.9%** | 25.8% |

- **Hallucination:** neither model produced text on 20 clips of pure noise or silence.
- **Banking entities** (amounts and due dates in 10 Hinglish calls): v3.0 got both right in 100% of clean, phone and 10 dB calls; both models dropped to 80% at 0 dB.

**Takeaway:** use v3.0 for clean audio and code-mixed banking calls; v2.5 holds up better on very noisy lines and answers about 20 ms faster.

<p align="center">
  <img src="docs/wer_by_condition.png" width="48%" alt="WER by condition" />
  <img src="docs/wer_vs_latency.png" width="48%" alt="WER vs latency" />
</p>

The scope is read and synthetic speech under simulated degradation, not real call-centre recordings.

## Run it

```bash
git clone https://github.com/dragyo7/calllens-stress-lab.git
cd calllens-stress-lab
python -m venv .venv && source .venv/bin/activate    # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env                                 # add your GNANI_API_KEY

uvicorn app.main:app --host 127.0.0.1 --port 8000     # open http://127.0.0.1:8000
```

With Docker: `docker compose up --build -d`, then check `http://localhost:8000/api/health`.

Live provider calls are off by default (`ALLOW_LIVE_API=0`), and a hard cap limits how many calls a run can make.

## Tests

```bash
pytest -q
```

The suite runs offline using fixtures, so it spends no API credits. From a fresh clone, 143 tests pass and 15 are skipped, because they need the benchmark data folder (`DATA_DIR`, default `../calllens-data`).

## Project structure

```
app/            FastAPI app, REST + WebSocket routes, web UI
calllens/       audio degradation, ASR/TTS clients, metrics, caching
scripts/        benchmark runners and figure generation
tests/          offline test suite
docs/           figures, diagrams, screenshots
Documentation/  architecture, API reference, decisions, full report
```

## Documentation

[Full report](Documentation/FULL_README.md) · [Architecture](Documentation/SYSTEM_ARCHITECTURE.md) · [API reference](Documentation/API_REFERENCE.md) · [Engineering decisions](Documentation/ENGINEERING_DECISIONS.md) · [Testing strategy](Documentation/TESTING_STRATEGY.md)

## Credits

Speech models by [Gnani.ai](https://gnani.ai). Benchmark audio from Google's FLEURS dataset (CC BY 4.0).

Built by [Abhyudaya Aware](https://github.com/dragyo7).

## License

[MIT](LICENSE) for the code. FLEURS audio is CC BY 4.0 and is not included in this repository. Gnani's models and SDK have their own terms.
