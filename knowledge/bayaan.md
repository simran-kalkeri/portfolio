---
id: bayaan
title: Bayaan
visibility: public
repository: https://github.com/simran-kalkeri/bayaan
live: https://bayaan-v46e.onrender.com
status: complete
---

# Bayaan

## Summary
Bayaan is a voice-first assistant that helps people in India file a police complaint by speaking. A person talks in Kannada, Hindi or English, or a mix of them, without choosing a language: Bayaan detects the language from their voice and replies the same way they talk. It asks a few short spoken questions, writes a formal complaint with suggested BNS sections from a verified list, reads it back for spoken corrections, tells the person what to say at the station under BNSS Section 173, files it on a simulated e-FIR portal and sends status updates on Telegram. Its tagline is "Aap boliye. Bayaan hum likhenge." ("You speak. We write the statement.")

## Why Simran built it
Bayaan was built by a team that included Simran for the India Runs on Voice challenge (Scaler × Wispr Flow), in the Civic services track. The project shows that a complaint can be taken entirely by voice, in the language and code-mix a person actually speaks, with replies fast enough to feel like a conversation.

## The problem
Bayaan addresses how hard it can be to write a formal police complaint: the person has to know what details to include, which legal sections apply and how to phrase it, often in a language they do not write comfortably. Bayaan lets them simply speak, in Kannada, Hindi, English or a mix, and turns the conversation into a formal complaint in English and in their own language.

## How it works
A Bayaan conversation turn is designed to stay under 3 seconds:
1. While the person speaks, the browser cuts the audio at natural pauses and transcribes each piece right away (`/api/stt`), so only the last second or two is left when they stop. Each piece also reports its language.
2. `/api/turn-stream`, a server-sent events stream, decides the language by a vote over the pieces and immediately plays a cached acknowledgement in that language ("ಸರಿ", "ठीक है" or "Okay").
3. The LLM streams its reply in a fixed `META / SAY / DATA` format in the person's language and style. As soon as the spoken question (`SAY`) is complete, text-to-speech starts while the structured facts (`DATA`) are still streaming.
4. Drafting the complaint starts while the last line is still being spoken.

After the conversation, Bayaan shows the complaint for read-back and voice correction, the letter in two languages, the person's rights, filing on the simulated e-FIR portal, a Telegram QR code for updates and a PDF. A `/track` page shows complaint status and a `/pipeline` dashboard shows every stage of the last turn with its timing against the 3-second target.

## Architecture
Bayaan follows "one job, one provider, one fallback":
- Hearing (speech to text, language auto-detected, code-mix kept): Sarvam Saaras v4, with Groq Whisper large-v3 as the fallback.
- Thinking (questions and facts): Groq `openai/gpt-oss-120b`, streamed, falling back to `gpt-oss-20b` and then Sarvam-105B.
- Speaking (text to voice, following the reply's script): Sarvam Bulbul v4-flash, falling back to the phone's built-in voice.
- Translating the letter: Sarvam Translate, with the LLM as the fallback.
- Storing cases: Upstash Redis on hosts without a disk, or a local file.
- Status updates: a Telegram bot, with the `/track` page as the fallback.

Language detection lives only in `lib/language.ts`; the streamed turn is in `lib/turnStream.ts`, pause-cut recording in `lib/client/recorder.ts`, the verified legal sections in `lib/legal.ts` and the pipeline dashboard in `lib/trace.ts`.

## Key design decisions
- Bayaan has no language picker: the language is detected from the voice and the reply matches the person's own mix of languages.
- Legal sections are suggested only from a verified list of BNS sections, not generated freely.
- Every service has a fallback, so either Sarvam or Groq alone is enough for a working conversation.
- The e-FIR portal and officer desk are a clearly labelled simulation showing how the integration would work.
- Security: no public endpoint lists complaints, what callers said is visible only to the officer desk, AI and speech endpoints are rate-limited per IP with a daily cap for the whole server, and complaint IDs are cryptographically random.

## Results and evaluation
Bayaan was measured on the production build with real Kannada, Hindi and English speech over 18 turns with language auto-detection on: the median time until the reply's voice was ready was 1.8 seconds, the slowest was 2.6 seconds, all 18 turns were under 3 seconds, and the language was detected correctly in 18 of 18 turns.

## Tech stack
Bayaan is a Next.js app using Sarvam (Saaras v4 speech-to-text, Bulbul v4-flash text-to-speech, Sarvam Translate), Groq (gpt-oss models and Whisper large-v3), server-sent events, Upstash Redis, a Telegram bot, Docker Compose and Render.

## Links
- Repository: https://github.com/simran-kalkeri/bayaan
- Live demo: https://bayaan-v46e.onrender.com (the first load after idle can take about 50 seconds)

## Frequently asked questions
**What languages does Bayaan understand?**
Kannada, Hindi and English, including a mix of them in the same sentence. Bayaan detects the language from the voice and replies the same way.

**How fast does Bayaan reply?**
In a measured run of 18 turns, the median time until the reply's voice was ready was 1.8 seconds, and every turn was under 3 seconds.

**Does Bayaan file real police complaints?**
No. Bayaan writes the complaint; the e-FIR portal it files on is a clearly labelled simulation. It is not legal advice.
