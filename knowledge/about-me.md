---
id: about-me
title: About Simran
visibility: public
status: complete
---

<!--
Everything here can be shown to visitors word for word. Only include what Simran is happy to make public.
Lines starting with TODO(Simran) are stripped before the chatbot sees this file.
-->

# About Simran

## Who Simran is
Simran Kalkeri is a computer science student at KLE Technological University, majoring in Computer Science with a specialisation in Artificial Intelligence. She is in a four-year degree that started in 2023, and she graduates in August 2027. She builds across three areas: data systems, AI agents and machine learning, and connected hardware.

## What Simran builds
Simran's projects fall into three kinds of work. Data systems, such as a payment reconciliation engine and the EchoLens customer-feedback platform. AI and machine learning, such as a vision-language-action web agent, an adaptive AI tutor, a self-healing ML pipeline agent and a domain-generalisation project. Connected hardware, such as an ESP32-based smart helmet that detects crashes. Several projects combine these: the smart helmet pairs hardware with a server, a mobile app and a dashboard.

## How Simran likes to work
Simran likes building complete systems end to end rather than isolated models: data pipelines with tests and evaluation, agents with guardrails and human review, and hardware connected to real dashboards. She enjoys the part of a project where an idea has to survive contact with real constraints, such as messy data, a microcontroller's memory limits or a model that must never invent an answer, and she tends to measure her work and write it up clearly so others can understand and reuse it.

## How Simran handles problems and getting stuck
When Simran is stuck on a hard problem, her projects show the same approach: pin down exactly what is failing, fix that cause, and add a safeguard so it cannot fail the same way again. On the Smart Helmet, TensorFlow Lite Micro could not run the converted crash model, so she wrote a script that patches the model with float32 weights for the ESP32. On EchoLens, free-tier rate limits kept stopping the AI steps, so she built a client that backs off, falls back to another model and retries bad output. On Cobot, she made exams fail closed rather than start with an incomplete paper.

## Simran's strengths
Simran's strengths show in her projects. She builds complete systems end to end, from data and models to the app people use. She designs for reliability, with guardrails, retries and human review wherever AI could be wrong. She measures results instead of assuming them, for example timing every Bayaan voice turn (median 1.8 seconds) and comparing DC-SAM against the same backbone on DomainBed. She also documents her work clearly so others can use it. Her achievements include a Best Paper award at ComSIA 2026 and a 17th-place global finish in the WiDS Datathon 2025.

## Simran's weaknesses and areas to grow
Simran's main area to grow is industry experience, which is still early: one completed internship at KnitSpace in 2025 and a current one at Havells. She makes up for it by testing her work with real users, as with Cobot and real students. She also tends to take on ambitious projects, so she plans them in versions: the Self-Healing ML Agent went from a tabular prototype to a rebuilt multimodal version, and the Synapse AI Tutor started as a Streamlit prototype before being rebuilt with FastAPI and React.

## How Simran learns new things
Simran learns new tools by building real projects with them. She took on 4-bit QLoRA fine-tuning of a vision-language model for the Web VLA Agent, TensorFlow Lite Micro on an ESP32 for the Smart Helmet, and LangGraph agents for the Self-Healing ML Agent. She was selected for the Amazon ML Summer School 2026 cohort, and as technical lead of her college's Data Science Club she runs workshops and mentors peers.

## Leadership, collaboration and deadlines
Simran is comfortable leading and working with others under deadlines. She was the lead organiser and technical lead of the Ignitrix Hackathon 2026, a state-level event, where she also taught a workshop on agentic AI. Her team qualified in the Smart India Hackathon 2025 with TouristGuardian, and she built the Synapse AI Tutor with a team during a Gen AI hackathon and Bayaan with a team for the India Runs on Voice challenge. Cobot, DC-SAM and Youth Competency Graph were team projects too. She is a core member of the AWS Student Builder Group.

## Skills and tools
Simran's main languages are Python, TypeScript, JavaScript and C++. For applications and data she uses React, Next.js, Node.js, FastAPI, Flask, PostgreSQL, MongoDB and PySpark. For AI and retrieval she uses LangGraph, Groq, Ollama, Hugging Face Transformers, PyTorch, scikit-learn, QLoRA fine-tuning, FAISS and BM25 search. For connected hardware she uses ESP32, MPU6050 motion sensors, MQTT and TensorFlow Lite. These are technologies used in her projects; the project documents describe how each was used.

## Experience
Simran is currently a project intern at Havells, which she joined in mid-2026, working on offline appliance command parsing. The details of this work are confidential.
From June to August 2025, Simran was a software engineering intern at KnitSpace, where she built a search and recommendation engine for e-commerce products: a structured query parser and a search engine with fuzzy matching, ranking and recommendations. This is the Kintsugi Search Engine project on her portfolio, which she rebuilt in December 2026.

## Internship at Havells
Simran's internship at Havells is confidential work, so only its problem statement and objectives are shared here.
Problem statement: home appliances are usually controlled through fixed buttons and menus. The internship explores letting people control an appliance with plain-language commands, fully offline, using a small language model that runs on a low-cost ESP32 microcontroller.
Objectives: understand plain-language commands on the device itself without any cloud connection; turn each request into a valid and safe command for the appliance; and work within the memory and response-time limits of a microcontroller.
Everything else about the Havells internship, including methods, models, data and results, is confidential. Visitors with questions about it can contact Simran directly.

## Achievements and papers
Simran won the Best Paper award at ComSIA 2026 for her published research on reinforcement learning for dynamic pricing. She ranked 17th globally in the WiDS Datathon 2025, among more than 1,000 international teams, and was selected for the Amazon ML Summer School 2026 cohort.

## Hackathons and leadership
Simran was the lead organiser and technical lead of the Ignitrix Hackathon 2026 (Agent AI Hack Ignitrix), a state-level event at her college, where she also delivered a workshop on agentic AI using her Email Summarizer project as the worked example. Her team qualified in the Smart India Hackathon 2025 with TouristGuardian, a tourist-safety system for the tourism theme that uses a blockchain for tamper-evident records. The Synapse AI Tutor was built for a Gen AI class hackathon and assessed by the course's Gen AI teacher. Simran is also a core member of the AWS Student Builder Group, a student-led community for hands-on cloud learning, and the technical lead of her college's Data Science Club, where she organises workshops and mentors peers.

## Interests
Outside of building things, Simran is a keen reader with a particular love for literature.

## Contact
Visitors can reach Simran by email at kalkerisimran26@gmail.com, on LinkedIn at https://www.linkedin.com/in/simran-kalkeri, or on GitHub at https://github.com/simran-kalkeri. The contact section at the bottom of the portfolio has all three.

## What the guide does not cover
The project guide only knows what is written in Simran's project and profile documents, and her internship work at Havells is confidential beyond its problem statement and objectives. It does not have, and will not guess, personal details such as her age, address, phone number, family, grades, salary expectations or opinions about other people or companies. For anything not covered, visitors should contact Simran directly.
