# Agent Coding Lab

A collection of lightweight agent orchestration experiments exploring structured LLM workflows, multi-stage reasoning pipelines, tool calling, validation loops, and deterministic AI execution patterns.

This repository focuses on designing practical orchestration layers around LLMs rather than treating the model as a single standalone API call.

The primary project in this repository implements a multi-stage “Content Creation Squad” agent pipeline that:
- researches a topic,
- generates a short-form video script,
- validates the generated content,
- and performs bounded revision cycles using structured feedback.

---

# Problem Overview

The goal of the project is to build a deterministic multi-stage AI workflow system capable of coordinating multiple specialized LLM roles.

The system simulates an agent pipeline where:
1. A **Researcher** generates concise factual insights
2. A **Script Writer** converts insights into short-form video content
3. A **Validator** evaluates quality and formatting constraints
4. The orchestration layer handles retries and revision feedback loops

The implementation emphasizes:
- structured JSON outputs
- schema validation
- bounded retry loops
- deterministic orchestration
- clean separation of agent responsibilities

---

# High-Level Architecture

```text
User Input
    ↓
Agent Orchestrator
    ↓
Researcher LLM
    ↓
Script Writer LLM
    ↓
Validator LLM
    ↓
Feedback / Retry Loop
    ↓
Final Validated Output
```

---

# Core Workflow

```text
User provides topic
        ↓
Researcher generates 5 structured insights
        ↓
Script writer generates short-form video script
        ↓
Validator evaluates constraints
        ↓
If validation fails:
    feedback returned
    script revised
    validation retried
        ↓
Final validated script returned
```

---

# Features

## Multi-Stage Agent Pipeline

Implements a coordinated workflow where multiple specialized LLM roles collaborate through structured orchestration.

## Structured JSON Outputs

Uses schema-driven responses to ensure deterministic interactions between orchestration logic and LLM-generated content.

## Validation & Revision Loop

Supports bounded retry cycles using validator feedback to improve output quality while avoiding infinite execution loops.

## Separation of Concerns

Clearly separates:
- orchestration logic
- role-specific prompting
- validation
- and tool execution

into isolated components.

## Lightweight Agent Runtime Exploration

Includes simplified examples demonstrating:
- tool calling
- control loops
- message passing
- and iterative agent execution patterns.

---

# Example Agent Pipeline

## Researcher Role

Generates exactly 5 concise insights about a topic.

Example:
```text
Topic → "James Webb Space Telescope"
```

Output:
```json
{
  "insights": [
    "...",
    "...",
    "..."
  ]
}
```

---

## Script Writer Role

Converts structured insights into a short-form vertical video script:
- under 120 words
- engaging tone
- optimized for TikTok/Reels style content

---

## Validator Role

Checks:
- word count limits
- tone suitability
- formatting cleanliness

Returns structured validation output:

```json
{
  "passed": true,
  "feedback": ""
}
```

---

# Repository Structure

```text
.
├── agent.py
├── main.py
├── sample_agent.py
├── plan.md
│
├── llm_callers/
│   ├── researcher.py
│   ├── script_writer.py
│   └── validator.py
│
├── schemas/
│   └── validation_result.py
```

---

# Key Components

## `agent.py`

Primary orchestration layer responsible for:
- coordinating pipeline stages
- managing retries
- propagating validation feedback
- controlling execution flow

---

## `llm_callers/`

Contains isolated role-specific LLM callers:
- researcher
- script writer
- validator

Each role is independently scoped with specialized prompting and output expectations.

---

## `sample_agent.py`

A lightweight educational prototype demonstrating:
- iterative agent loops
- tool calling
- message passing
- external tool execution
- and conversational orchestration patterns

This file serves as a simplified conceptual reference for how modern AI agents operate internally.

---

# Example Concepts Explored

- LLM orchestration patterns
- Multi-agent workflow design
- Structured outputs
- JSON schema validation
- Retry/revision loops
- Tool/function calling
- Stateful conversational pipelines
- Deterministic AI workflows
- Human-in-the-loop execution
- Agent control loops

---

# Technology Stack

- Python
- OpenAI API
- Pydantic
- JSON Schema Validation
- dotenv

---

# Running the Project

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Configure Environment

Create a `.env` file:

```env
OPENAI_API_KEY=your_api_key_here
```

---

## Run the Agent

```bash
python main.py "The James Webb Space Telescope"
```

---

# Example Execution Flow

```text
Attempt: 1
Researcher generates insights
Script writer generates script
Validator evaluates output

If validation fails:
    feedback generated
    script revised
    validation retried

Final validated script returned
```

---

# Design Goals

This project intentionally focuses on orchestration reliability rather than UI or frontend concerns.

Primary engineering goals:
- deterministic execution
- explicit orchestration boundaries
- bounded retries
- structured role separation
- schema-driven validation
- maintainable workflow composition

---

# Future Improvements

Potential future enhancements include:
- async execution pipelines
- streaming responses
- persistent conversation memory
- generalized tool registries
- multi-agent collaboration frameworks
- DAG-based workflow execution
- observability and tracing
- web UI integration
- retrieval-augmented context loading

---

# Purpose of the Project

This repository was built as an exploration of modern AI agent execution patterns and structured orchestration workflows.

The focus is not simply generating text with an LLM, but designing reliable execution systems where:
- multiple specialized roles
- orchestration logic
- validation layers
- and bounded control loops

work together cohesively to produce deterministic outputs.
