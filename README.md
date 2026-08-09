# EduGPT — AI-Powered Personalized Learning Assistant

EduGPT is an AI-powered learning assistant that turns a learner's topic, goals, and difficulty level into a structured learning roadmap and then provides an interactive AI instructor to guide the learner through it.

## What it does

- **Personalized curriculum generation** — creates a learning plan from the learner's topic, level, and goals.
- **Multi-role curriculum design** — separates curriculum specification, roadmap design, and final syllabus editing.
- **Interactive AI instructor** — teaches from the generated syllabus while maintaining conversation context.
- **Progressive learning flow** — moves through concepts in sequence instead of producing disconnected answers.
- **Practical learning** — includes activities, checkpoints, examples, and a capstone-oriented progression.
- **Gradio interface** — provides a simple two-stage workflow for planning and instruction.

## Architecture

```text
Learner
   │
   ├── Topic + Difficulty + Goals
   │
   ▼
Curriculum Specification Agent
   │
   ▼
Curriculum Architect
   │
   ▼
Final Syllabus Editor
   │
   ▼
Personalized Learning Plan
   │
   ▼
Stateful AI Instructor
   │
   ├── Context-aware explanations
   ├── Examples & exercises
   ├── Checks for understanding
   └── Next-step guidance
```

## Tech Stack

- Python 3.10+
- OpenAI API
- Gradio
- python-dotenv
- Prompt-based multi-agent curriculum generation
- Stateful conversational instruction

## Project Structure

```text
EduGPT-main/
├── src/
│   ├── generating_syllabus.py   # Personalized curriculum generation
│   ├── teaching_agent.py        # Stateful AI instructor
│   ├── run.py                   # Gradio application
│   └── EduGPT.ipynb             # Exploratory notebook
├── diagram.png
├── .env.example
├── requirements.txt
└── README.md
```

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/Dinah-02/EduGPT.git
cd EduGPT
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the OpenAI API

Copy `.env.example` to `.env` and add your key:

```env
OPENAI_API_KEY=your_api_key_here
OPENAI_MODEL=gpt-4o-mini
```

Never commit `.env` or your API key.

### 5. Launch EduGPT

```bash
python src/run.py
```

## Learning Flow

1. Enter a topic you want to learn.
2. Select your difficulty level.
3. Add optional learning goals.
4. Generate a personalized syllabus.
5. Open the **AI Instructor** tab.
6. Ask questions, request explanations, and work through the learning plan interactively.

## Design Decisions

### Structured curriculum before instruction
The instructor is grounded in a generated learning plan rather than answering every question independently. This gives the learning experience a clear progression.

### Separate curriculum roles
The planning stage uses specialized roles for specification, architecture, and editing. This keeps curriculum generation focused on learning outcomes and sequencing.

### Stateful instructor
The instructor maintains recent conversation context and the active syllabus so follow-up questions can be answered in context.

## Future Improvements

- Persistent learner profiles and progress tracking
- Automatic quizzes and assessments
- Retrieval-augmented learning material
- Lesson completion and skill analytics
- Exportable study plans
- Support for additional LLM providers

## Project Status

This is a portfolio-focused implementation of an AI learning assistant. The codebase emphasizes curriculum generation, conversational instruction, prompt design, and a simple learner-facing interface.
