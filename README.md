# 🎙️ TalkDigest

**Turn talk recordings into searchable transcripts and AI summaries.**

Upload an audio file, get a timestamped transcript from Whisper and concise summary with keywords from an LLM, all through REST APIs built as microservices.

![Status](https://img.shields.io/badge/status-work_in_progress-orange)
![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)
![Whisper](https://img.shields.io/badge/faster--whisper-speech--to--text-6E40C9)
![OpenAI](https://img.shields.io/badge/OpenAI-API-412991?logo=openai&logoColor=white)
![MongoDB](https://img.shields.io/badge/MongoDB-47A248?logo=mongodb&logoColor=white)
![AWS S3](https://img.shields.io/badge/AWS_S3-MinIO-569A31?logo=amazons3&logoColor=white)
![Docker](https://img.shields.io/badge/Docker_Compose-2496ED?logo=docker&logoColor=white)

> 🚧 **Work in progress.** This repository is being built step by step. See the roadmap below.

## How it works

1. **Upload** an audio file for a talk. The API answers immediately with `202 Accepted` and a job id.
2. **Transcribe** in the background with Whisper (faster-whisper, running locally on CPU).
3. **Store** the timestamped segments in the transcripts service.
4. **Summarize** the transcript into a short summary and keywords with the OpenAI API.

## Architecture (planned)

```mermaid
flowchart LR
    C([Client]) -->|1. upload audio| STT
    STT[stt service<br/>FastAPI + faster-whisper] -->|audio file| S3[(S3 / MinIO)]
    STT -->|job status| M1[(MongoDB<br/>stt)]
    STT -->|2. segments| TR[transcripts service<br/>FastAPI]
    TR --> M2[(MongoDB<br/>transcripts)]
    TR -->|3. summarize| AI{{OpenAI API}}
    C -->|4. get summary| TR
```

## Tech stack

| Area | Technology |
|---|---|
| APIs | Python 3.12, FastAPI, Pydantic |
| Speech-to-text | Whisper via faster-whisper |
| Summaries | OpenAI API with structured outputs |
| Data | MongoDB (database per service) |
| File storage | AWS S3 (MinIO for local development) |
| Infrastructure | Docker, Docker Compose |
| Testing | pytest with fakes for the model, LLM and storage |

## Roadmap

- [x] Project setup
- [ ] Whisper and OpenAI experiments, with model benchmarks
- [ ] `stt` service: audio upload, async jobs, background transcription
- [ ] `transcripts` service: segments in MongoDB
- [ ] AI summary and keywords with OpenAI
- [ ] Service-to-service communication with failure handling
- [ ] Audio storage in S3 (MinIO locally)
- [ ] Full stack with Docker Compose
- [ ] Quick start, API docs and design notes