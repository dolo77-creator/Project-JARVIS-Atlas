# Project JARVIS Atlas

## Architecture Overview

Atlas is the persistent memory subsystem for Project JARVIS.

Its responsibility is to store, retrieve, organize, and eventually reason over
all long-term information used by the JARVIS platform.

---

# Layered Architecture

```
Applications
        │
        ▼
Atlas SDK
        │
        ▼
Atlas Service
        │
        ▼
Memory API
        │
        ▼
Repositories
        │
        ▼
SQLAlchemy ORM
        │
        ▼
PostgreSQL
```

---

# Components

## SDK

Public interface.

```python
from atlas import Atlas

atlas = Atlas()
```

---

## Service Layer

Coordinates:

- Projects
- Knowledge
- Decisions
- Conversations

using a single SQLAlchemy session.

---

## Memory API

High-level interface.

```python
atlas.memory.remember()

atlas.memory.recall()

atlas.memory.search()

atlas.memory.conversations.add()
```

---

## Repository Layer

Repositories isolate database access.

Current repositories:

- ProjectRepository
- KnowledgeRepository
- DecisionRepository
- ConversationRepository

---

## Database

Current tables:

- projects
- knowledge
- decisions
- conversations

---

# Design Principles

- Dependency Injection
- Repository Pattern
- Layered Architecture
- Single Responsibility
- SDK First
- One shared SQLAlchemy session

---

# Roadmap

Current Milestone:

M18

Next:

M19 Timeline Engine

M20 Event Bus Integration

M21 Semantic Memory

M22 Embeddings

M23 Reasoning Engine