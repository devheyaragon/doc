# Aragon AI Assistant — Security & Safety FAQ

**System:** Aragon Maestro | Model: Qwen (via llama.cpp); with AI Boost also DeepSeek (Scaleway) | Interface: llama-ui + custom MCP servers  
**Audience:** Clients and end users  
**Last updated:** December 2026

---

## Overview

This document answers the most common questions clients ask about the AI model used in the Aragon assistant, its safety profile, and the specific measures in place to protect user data and system integrity. It is intended to be honest, transparent, and technically accurate.

> **Questions 1 to 5 are about the AI on the Maestro itself, question 6 is about AI Boost.** With the option **AI Boost**, voice commands that Aragon does not understand itself and the questions in the Aragon AI Chat go to an AI service in Paris (Scaleway). AI Boost is off until it is switched on with an API key of your own. What is sent: [AI Boost setup guide](cloud-ai-server-setup-guide.md#what-is-sent-to-scaleway).

---

## Q1 — What AI model does Aragon use, and why is it sometimes described as "unsafe"?

### The Model

Aragon uses **Qwen**, a family of large language models (LLMs) developed by **Alibaba Cloud** and released as open-weight models under permissive licenses. The specific variant runs locally via **llama.cpp**, a widely used open-source inference engine.

### What "Unsafe" Actually Means

The term "unsafe" in AI safety literature does **not** mean the system is dangerous to use or that your data is at risk. It refers specifically to **content guardrail weaknesses** — meaning the model can sometimes be manipulated (via adversarial inputs known as "jailbreaks") into generating harmful text such as malware code, dangerous recipes, or scam content.

Independent evaluations have rated Qwen models as critically weak in this dimension. Comparable issues exist in models from DeepSeek and, to varying degrees, in Western models such as GPT-4 and Llama. No commercial LLM today is rated fully safe against all adversarial inputs.

### What This Means in Practice

For the Aragon deployment:

- The model gets only the **tools that Aragon offers**; a request for any other tool is not carried out
- All model outputs are scoped through **custom MCP servers** that restrict what actions the model can take
- The model has **no internet access of its own**; look-ups such as the weather or a web search are carried out by separate tools
- The assistant is **not suitable for safety-critical or high-risk decisions** (medical, legal, financial advice requiring regulatory compliance)

---

## Q2 — Is Qwen a Chinese model? Should I be concerned about data going to China?

### Model Origin vs. Data Destination

Qwen is developed by Alibaba Cloud, a Chinese company, and is subject to Chinese jurisdiction in its cloud form. However, the Aragon deployment uses the **open-weight version** of Qwen — the model weights are downloaded once and run entirely on local infrastructure.

This means:

- No queries, prompts, or responses are sent to Alibaba Cloud servers
- The model itself makes no calls to any external service
- Alibaba has no technical ability to access conversation data

### GDPR Implications

As long as AI Boost is off, the AI processes everything locally. The deployment therefore satisfies **GDPR Article 25** (data protection by design and by default) and avoids **Article 44** obligations on cross-border data transfers. The operator acts as a **user of an open-weight model**, not as a cloud service subscriber — a legally distinct and lower-risk role under the EU AI Act.

---

## Q3 — Is the system 100% safe?

### The Honest Answer

No AI system is 100% safe — and any vendor making that claim should be challenged. The Aragon assistant offers strong, demonstrable safeguards, but like all LLM-based systems it carries inherent limitations that clients should understand.

**What is guaranteed:**

- User data does not leave the local infrastructure, as long as AI Boost is off. The only exception: for a question about the weather, news or facts, the place or the search words go to the look-up service
- The model weights do not contain executable code or hidden exfiltration mechanisms — GGUF format (used by llama.cpp) is non-executable weight data
- Tool access (file system, APIs, shell commands) is controlled exclusively through scoped MCP servers; the system does not expose OS-level commands
- Model checkpoint integrity is verifiable via SHA-256 hashes matched against official Qwen releases on HuggingFace

**What cannot be guaranteed:**

- Factual accuracy of all responses — LLMs can hallucinate or produce plausible-sounding incorrect information
- Perfect resistance to adversarial prompts — a determined user crafting malicious inputs may elicit unexpected outputs
- Suitability for high-stakes decisions — the assistant is designed for general-purpose use, not for regulated or safety-critical domains

---

## Q4 — How can clients verify these safety claims?

Technical evidence is available on request for each claim:

| Claim | Verification Method |
|---|---|
| No outbound data transmission by the model | Network traffic capture (Wireshark/tcpdump) during live inference session showing zero external connections |
| Clean model weights | SHA-256 hash of GGUF files compared against official Qwen HuggingFace checksums |
| Non-executable weights | llama.cpp source code review confirming GGUF is interpreted-only; no shell execution path from weights |
| MCP tool access is scoped | Review of MCP server configuration showing explicit permission boundaries |
| No OS-level shell exposure | Confirmation that llama.cpp is not running with `--tools all` flag, which would expose `exec_shell_command` and file I/O tools |
| Only offered tools are carried out | Code review confirming that a request for any other tool is not carried out |

---

## Q5 — What risks remain, and how are they managed?

### Residual Risks

| Risk | Likelihood | Mitigation |
|---|---|---|
| Hallucination (false but confident answers) | Medium | Human review recommended for all decisions; assistant should not be sole source of truth |
| Prompt injection via adversarial user input | Low–Medium | MCP servers restrict what the model can do; a routine is saved only after you have confirmed it |
| Unexpected agentic behavior | Low | No internet access of its own; only the tools that Aragon offers |
| Model bias or politically filtered outputs | Low (local model) | No live content filtering from Alibaba; model behavior is static post-deployment |
| GGUF supply chain compromise | Very Low | Only the official Qwen files are used; their checksums can be compared with the published ones |

### Not a Risk in This Deployment

- **Data sent to China**: The model on the Maestro makes no connections of its own; with AI Boost, the models run in Paris (see question 6)
- **Real-time surveillance**: The model has no persistent memory between sessions unless explicitly implemented
- **Malware in weights**: GGUF format cannot execute arbitrary code; llama.cpp is the sole runtime

---

## Q6 — AI Boost also uses Qwen and DeepSeek. Can these models "call home"?

### Which Models AI Boost Uses

AI Boost is an option and off by default. It currently (December 2026) uses these open-weight models:

| Task | Model | Made by |
|---|---|---|
| Understanding speech | Whisper large v3 | OpenAI (USA) |
| Voice commands, questions, chat | Qwen3 235B | Alibaba Cloud (China) |
| Checking the Maestro and creating routines in the chat | DeepSeek V4 Flash, DeepSeek V4.1 Flash | DeepSeek (China) |

The models do not run at the companies that made them. **Scaleway**, a French company, runs them on its own servers in Paris. According to [Scaleway's privacy policy](https://www.scaleway.com/en/docs/generative-apis/reference-content/data-privacy/), the makers of the models have no access to your data, and your data is not used to train the models. Scaleway does not store what you say or ask. Only to investigate errors or misuse can it keep single requests, for up to two weeks.

### Why We Are Confident That No Model Calls Home

A model is a file of numbers. It can only produce text. It cannot open a connection, start a program or send anything by itself. Only the programs around it can do that, and we have left no door open to its maker:

- **The model on the Maestro** runs in llama.cpp, which answers only programs on the Maestro itself.
- **The models of AI Boost** run at Scaleway, without a connection to third-party services, as Scaleway states.
- **Every model gets only the tools that Aragon offers**, for example for controlling the home, the weather, a calculator, Wikipedia or a web search. There is no tool for running commands or programs, and none for uploading files.
- **A routine can send an email**, but only to addresses that you have entered yourself, and only after you have confirmed the routine.
- **Opening a web page** is the only tool where a model chooses the internet address itself, for example to read a page from a search result. It can only read pages, and the addresses of Alibaba and DeepSeek are blocked. With AI Boost, voice commands never have this tool. The Aragon AI Chat has it only if you switch off the **Aragon System** tools in that chat. The small AI on the Maestro itself can use it to answer a question.

---

## Summary for Clients

The Aragon AI assistant uses Qwen, an open-weight model running entirely on local infrastructure with no external data transmission, as long as the option AI Boost is off. The label "unsafe" in AI safety benchmarks refers to content guardrail weaknesses shared by virtually all current LLMs — not to data security or surveillance risks. The local deployment architecture eliminates the primary concerns associated with Chinese-origin models. Verifiable technical evidence for all safety claims is available on request.

> **For critical decisions, always apply human judgment. The assistant is a tool, not an authority.**

