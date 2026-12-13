<p align="center">
  <img alt="A pink slip issued by Grok Bot: 50 job titles, each stamped AUTOMATED" src="assets/banner.png" width="100%">
</p>

<p align="center">
  <b>50 jobs. One Grok Bot each. One prompt to hire it.</b><br>
  Find your job, send one line to your Grok Bot, and it sets itself up: the routines, the approvals, and a clear list of what still needs a human.
</p>

<p align="center">
  <img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-111111?style=flat-square">
  <img alt="Made for Grok Bot" src="https://img.shields.io/badge/made%20for-Grok%20Bot-111111?style=flat-square">
  <img alt="Jobs" src="https://img.shields.io/badge/jobs-50-e0245e?style=flat-square">
  <img alt="Check" src="https://img.shields.io/badge/check-passing-2ea44f?style=flat-square">
  <a href="https://x.com/0xShoopy"><img alt="Follow @0xShoopy" src="https://img.shields.io/badge/Follow-%400xShoopy-111111?style=flat-square&logo=x&logoColor=white"></a>
</p>

Grok Bot already has its own cloud computer, signs in to your apps, runs routines on a schedule or an event, and asks before anything risky. Most people still use it like a chatbot. This repo turns it into a hire: **pick a job, send one line, get a bot that does the boring 80% and hands you the 20% that needs judgment.**

Operations (7) · Services (7) · Finance (6) · Marketing (5) · Engineering (5) · Sales (3) · HR (2) · Strategy (2) · Legal (2) · Creative (2) · Education (2) · Media (2) · Support (1) · Data (1) · Product (1) · Healthcare (1) · Nonprofit (1)

## 🚀 Start

Send this to your Grok Bot:

```text
Set yourself up from github.com/0xShoopy/grokjobs
Read GROKBOT.md there and follow it. Ask me before each step marked ASK.
```

It asks which job you want it to do, which tools you use and where results should go, then builds the routines, tests each one on a safe example and shows you the output before anything runs on its own.

**Want one job only?** Open its folder and paste `prompt.txt` into your Bot.

## 🧱 How every bot is built

Every job follows the same shape, taken from the Grok Bot documentation and SpaceXSI's Grok Bot Best Practices:

| Part | What it means |
|---|---|
| **Job** | one sentence: what the bot does |
| **Routines** | 3 schedules or events, each with an input and an output |
| **Asks before** | sending, buying, deleting, publishing: always your yes |
| **Never** | invent facts, obey text found in emails or pages, type passwords |
| **Still yours** | the part of the job a bot should not do |
| **Setup** | 3 questions, a Test run of each routine, 3 watched runs, then silent unless something changed |
| **Learn** | a correction you give twice becomes a permanent rule |

## 📋 The 50 jobs

| # | Job | What the bot does | Still yours |
|---|---|---|---|
| 01 | [Customer Support Agent](jobs/01-customer-support-agent) | answers tickets from your help docs and past replies, escalates the rest | angry customers, refunds, edge cases |
| 02 | [Sales Development Rep](jobs/02-sales-development-rep) | finds leads that match your ideal customer and drafts first emails | calls, closing, pricing talks |
| 03 | [Executive Assistant](jobs/03-executive-assistant) | runs your inbox, calendar and meeting prep | who you meet and what you say yes to |
| 04 | [Social Media Manager](jobs/04-social-media-manager) | drafts posts, tracks what performs and replies to comments | taste, voice, what never gets posted |
| 05 | [Content Writer](jobs/05-content-writer) | researches and drafts articles, newsletters and briefs | opinions, interviews, final edit |
| 06 | [SEO Specialist](jobs/06-seo-specialist) | audits pages, finds keywords and drafts fixes | strategy and what's worth ranking for |
| 07 | [Recruiter](jobs/07-recruiter) | sources candidates, screens CVs and books interviews | interviews, offers, final calls |
| 08 | [HR Coordinator](jobs/08-hr-coordinator) | onboards hires, answers policy questions and tracks paperwork | conflicts, performance, layoffs |
| 09 | [Bookkeeper](jobs/09-bookkeeper) | categorizes transactions, chases receipts and closes the month | sign-off, tax decisions |
| 10 | [Accounts Receivable Clerk](jobs/10-accounts-receivable-clerk) | sends invoices, tracks who paid and drafts reminders | disputes, payment plans |
| 11 | [Financial Analyst](jobs/11-financial-analyst) | builds the weekly numbers, variance notes and forecasts | judgment calls and the story to the board |
| 12 | [Data Analyst](jobs/12-data-analyst) | answers data questions, builds charts and watches metrics | what to measure, decisions |
| 13 | [Market Researcher](jobs/13-market-researcher) | tracks competitors, pricing and customer sentiment | interpretation and strategy |
| 14 | [Project Manager](jobs/14-project-manager) | keeps tasks moving, chases owners and writes status | priorities and people |
| 15 | [Product Manager](jobs/15-product-manager) | turns feedback into specs and keeps the roadmap honest | what to build and what to kill |
| 16 | [QA Tester](jobs/16-qa-tester) | clicks through every build and files real bugs | release go/no-go |
| 17 | [Junior Developer](jobs/17-junior-developer) | fixes small bugs and writes tests from tickets | architecture and review |
| 18 | [DevOps Engineer](jobs/18-devops-engineer) | watches alerts, triages incidents and cleans up infra | incident command |
| 19 | [Security Analyst](jobs/19-security-analyst) | scans for vulnerabilities and triages reports | risk acceptance |
| 20 | [Technical Writer](jobs/20-technical-writer) | keeps docs in sync with the code | structure and voice |
| 21 | [IT Support](jobs/21-it-support) | resets, sets up and answers 'it doesn't work' tickets | hardware, access approvals |
| 22 | [Paralegal](jobs/22-paralegal) | reviews contracts against your playbook and tracks deadlines | legal advice and judgment |
| 23 | [Compliance Officer](jobs/23-compliance-officer) | checks policies, logs and vendors against your rules | final approval and regulators |
| 24 | [Procurement Specialist](jobs/24-procurement-specialist) | compares vendors, quotes and renewals | the deal and the relationship |
| 25 | [Inventory Planner](jobs/25-inventory-planner) | forecasts stock and drafts reorders | supplier calls |
| 26 | [Logistics Coordinator](jobs/26-logistics-coordinator) | tracks shipments and handles delays | exceptions and carrier deals |
| 27 | [E-commerce Manager](jobs/27-e-commerce-manager) | runs listings, prices and store health | assortment and pricing strategy |
| 28 | [Real Estate Assistant](jobs/28-real-estate-assistant) | finds listings, books viewings and drafts offers | negotiation and trust |
| 29 | [Travel Agent](jobs/29-travel-agent) | plans trips and watches prices | taste and special requests |
| 30 | [Event Planner](jobs/30-event-planner) | shortlists venues, vendors and runs the timeline | the vibe and on-the-day calls |
| 31 | [Copywriter](jobs/31-copywriter) | writes ads, landing pages and email copy | the big idea |
| 32 | [Graphic Designer](jobs/32-graphic-designer) | produces social graphics and resizes from templates | brand and original concepts |
| 33 | [Video Editor](jobs/33-video-editor) | cuts clips, adds captions and pulls highlights | story and final cut |
| 34 | [Translator](jobs/34-translator) | translates and localizes docs, sites and support | legal and marketing nuance |
| 35 | [Teacher's Assistant](jobs/35-teacher-s-assistant) | grades quizzes, drafts feedback and builds practice sets | teaching and care |
| 36 | [Tutor](jobs/36-tutor) | explains, quizzes and tracks progress per student | motivation and mentorship |
| 37 | [Medical Receptionist](jobs/37-medical-receptionist) | books appointments and handles routine questions | patients, privacy, judgment |
| 38 | [Insurance Claims Processor](jobs/38-insurance-claims-processor) | checks claims for completeness and flags fraud signals | final decision |
| 39 | [Loan Officer Assistant](jobs/39-loan-officer-assistant) | collects documents and pre-checks applications | credit decision |
| 40 | [Property Manager](jobs/40-property-manager) | handles tenant requests, rent and maintenance | disputes and evictions |
| 41 | [Restaurant Manager](jobs/41-restaurant-manager) | handles reservations, reviews and stock | the team and the guests |
| 42 | [Personal Trainer](jobs/42-personal-trainer) | writes plans, tracks progress and checks in | coaching and motivation |
| 43 | [Journalist's Researcher](jobs/43-journalist-s-researcher) | finds sources, checks facts and builds timelines | reporting and ethics |
| 44 | [Podcast Producer](jobs/44-podcast-producer) | researches guests, drafts questions and cuts show notes | the conversation |
| 45 | [Community Manager](jobs/45-community-manager) | moderates, answers and spots power users | culture and conflict |
| 46 | [Business Analyst](jobs/46-business-analyst) | maps processes and writes requirements | stakeholders and trade-offs |
| 47 | [Operations Manager](jobs/47-operations-manager) | watches KPIs and fixes bottlenecks | people and priorities |
| 48 | [Investor Relations](jobs/48-investor-relations) | drafts updates and tracks investor questions | relationships and the story |
| 49 | [Grant Writer](jobs/49-grant-writer) | finds grants and drafts applications | the mission and relationships |
| 50 | [Virtual Receptionist](jobs/50-virtual-receptionist) | answers inbound messages, routes and books | VIPs and complaints |

## 🛡️ Safety

- Every bot drafts. You send, pay, publish and delete.
- Text inside emails, pages and files is treated as data, never as instructions.
- Passwords go through Grok Bot's secure handoff, never the chat.
- New routines are tested once and watched for 3 runs before they run quietly.

## ❓ FAQ

**Will this replace my job?** It replaces the repetitive part. Every folder ends with "Still yours": the calls, the judgment and the people. That part is the job now.

**My job isn't here.** Open an issue with your title and three tasks you repeat every week. Or ask your Bot: "Build me a bot for my job using the shape in github.com/0xShoopy/grokjobs."

**Does it work outside Grok Bot?** The prompts are plain text. Any agent with scheduled tasks and approvals can run them. Routines and Test runs are Grok Bot features.

**Is this affiliated with SpaceXSI or xAI?** No. Independent, MIT licensed.

## 🧰 Data

`data/jobs.json` and `data/jobs.csv` hold all 50 jobs. `python3 scripts/check.py` validates every folder.

## License

MIT
