---
id: email-summarizer
title: Email Summarizer Agent
visibility: public
repository: https://github.com/simran-kalkeri/email_summarizer_agent
status: complete
---

# Email Summarizer Agent

## Summary
The Email Summarizer Agent, also called Mailroom, is a Streamlit app that reads new Gmail messages, decides which ones matter, writes a one or two sentence summary with what to do and by when, and checks that summary before saving it. Afterwards you can ask questions about your mail. The first version was the worked example in Simran's workshop at Agent AI Hack Ignitrix, a hackathon she organised at her college as organiser and technical lead. It was rebuilt in December 2026.

## Why Simran built it
Simran built the Email Summarizer Agent as the worked example for the workshop on agentic AI that she gave at Agent AI Hack Ignitrix, the hackathon she organised at her college. It takes on a familiar problem, inbox overload, and shows the core pieces of an agent loop in a form participants could follow: read, draft, check, retry and store, with questions over the stored mail on top.

## The problem
The Email Summarizer Agent deals with inbox overload: reading every email to find what matters and what needs action takes time. A summary only helps if it can be trusted, so the agent also checks its own work.

## How it works
The Email Summarizer Agent handles each new email in these steps:
1. Read it from Gmail with read-only access, including HTML emails. Attachments are skipped, and emails already handled are not downloaded again.
2. Draft a priority (IMPORTANT or NORMAL), a summary and action items with a language model.
3. Check the figures in plain code: every figure, month and weekday in the summary has to appear in the email.
4. Ask the model for a second opinion on the summary.
5. If either check fails, send the draft back with the reason. After three tries the best one is kept and marked "Check this one yourself".
6. Save the result to SQLite straight away.
7. Answer questions from the saved mail, showing which emails were used.

## Architecture
The Email Summarizer Agent is one Streamlit app over a Python package, `mailroom/`: `gmail.py` handles sign-in and fetching, `parse.py` turns a message into plain text, `llm.py` talks to the model, `agent.py` runs draft, check and retry, `store.py` keeps results in SQLite with word search, and `search.py` finds mail by meaning and answers with sources. A sample inbox of 30 made-up emails lets people try it without Gmail.

## Key design decisions
- The Email Summarizer Agent catches made-up figures with code, not with another model.
- The retry is told what went wrong, so it can fix that problem.
- Emails are not trusted: the model is told never to follow instructions inside an email, and everything is shown as plain text.
- Gmail access is read-only; the app never sends, deletes or changes mail.
- It works with any OpenAI-style service. With a local Ollama model no mail leaves the computer; with Groq the text of each new email is sent to Groq.

## Results and evaluation
The Email Summarizer Agent has a benchmark over its sample inbox that counts right priorities, key facts kept, figures made up, and emails that managed to trick the model. The sample inbox includes HTML-only mail, fake urgency, two scams and an email that tries to give the model orders. Its tests run without a key or a Gmail account. The first version was demonstrated live in Simran's agentic AI workshop.

## Tech stack
- The Email Summarizer Agent uses Python 3.11+ and Streamlit.
- Gmail API with OAuth sign-in: reading messages.
- Groq (`openai/gpt-oss-120b` by default) or a local Ollama model: drafting, checking and answering.
- SQLite: results and word search.
- ChromaDB: search by meaning, with an optional LangChain retriever.
- pytest and GitHub Actions: tests.

## Challenges
The hardest part of building the Email Summarizer Agent was getting dependable verdicts from the self-checking step when the model's output was not always clean. The first version parsed the output leniently and retried on any failure. The current version checks figures and dates in plain code and tells the retry what went wrong.

- It also hit a Windows-specific hang where Python's `platform.system()` blocked when Streamlit was imported, so a small launcher works around it.

## Next steps
The Email Summarizer Agent is a tool for one person that runs on their own computer. A possible direction is a hosted version for several users.

## Links
- Repository: https://github.com/simran-kalkeri/email_summarizer_agent
- Project site: https://simran-kalkeri.github.io/email_summarizer_agent/

## Frequently asked questions
**What does the Email Summarizer Agent do?**
It reads new Gmail messages, marks each IMPORTANT or NORMAL, summarises it with action items, checks the summary, and lets you ask questions about your mail.

**Can it send or delete my emails?**
No. It uses Gmail's read-only access.

**Which LLM does it use?**
Groq's `openai/gpt-oss-120b` by default, or any OpenAI-style service, including a local Ollama model.

**How does it check summary quality?**
Code checks that every figure, month and weekday in the summary appears in the email. Then the model gives a second opinion. A rejected summary is redrafted with the reason, up to three tries.

**What was it built for?**
Agent AI Hack Ignitrix, a hackathon held at Simran's college. Simran was the organiser and technical lead, and she used the first version as the worked example in her workshop on agentic AI.

**Is it deployed anywhere?**
The app runs locally with Streamlit. Its project site shows how it works: https://simran-kalkeri.github.io/email_summarizer_agent/
