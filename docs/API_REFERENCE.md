# Atlas SDK API

## Creating Atlas

```python
from atlas import Atlas

atlas = Atlas()
```

---

## Projects

```python
atlas.projects.create(...)
atlas.projects.list()
```

---

## Knowledge Memory

```python
atlas.memory.remember(...)
atlas.memory.recall(...)
atlas.memory.search(...)
```

---

## Conversation Memory

```python
atlas.memory.conversations.add(...)
atlas.memory.conversations.history(...)
```

---

## Decisions

```python
atlas.decisions.create(...)
atlas.decisions.list()
```

---

## Cleanup

```python
atlas.close()
```