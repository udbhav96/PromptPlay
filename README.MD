# PromptPlay — Task Specification

## Project Overview

PromptPlay is a command-line application built with LangChain that routes user requests to different prompt templates based on task type.

Supported tasks:

1. Summarize text
2. Translate text
3. Explain code

The project uses:

* LangChain LCEL (`|` pipe syntax)
* ChatPromptTemplate
* Chat Models (Ollama)
* PydanticOutputParser
* Structured outputs

---

## Task 1: Summarize

### Purpose

Generate a concise summary and extract key points from a piece of text.

### Input Schema

```python
{
    "text": str
}
```

### Example Input

```python
{
    "text": "LangChain is a framework for building LLM applications..."
}
```

### Output Schema

```python
class SummaryOutput(BaseModel):
    summary: str
    key_points: list[str]
```

### Example Output

```json
{
    "summary": "LangChain helps developers build LLM-powered applications.",
    "key_points": [
        "Provides prompt abstractions",
        "Supports retrieval workflows",
        "Works with multiple model providers"
    ]
}
```

---

## Task 2: Translate

### Purpose

Translate text into a target language.

### Input Schema

```python
{
    "text": str,
    "target_language": str
}
```

### Example Input

```python
{
    "text": "Hello, how are you?",
    "target_language": "Spanish"
}
```

### Output Schema

```python
class TranslationOutput(BaseModel):
    translated_text: str
    target_language: str
```

### Example Output

```json
{
    "translated_text": "Hola, ¿cómo estás?",
    "target_language": "Spanish"
}
```

---

## Task 3: Explain Code

### Purpose

Explain a code snippet in simple language.

### Input Schema

```python
{
    "code": str,
    "language": str
}
```

### Example Input

```python
{
    "code": "def add(a, b): return a + b",
    "language": "Python"
}
```

### Output Schema

```python
class CodeExplanationOutput(BaseModel):
    explanation: str
    complexity: str
```

### Example Output

```json
{
    "explanation": "This function accepts two numbers and returns their sum.",
    "complexity": "O(1)"
}
```

---

## Routing Logic

The CLI selects a prompt template based on the chosen task.

```text
summarize
    ↓
summary_prompt

translate
    ↓
translation_prompt

explain_code
    ↓
code_explanation_prompt
```

Each prompt is composed using LCEL:

```python
prompt | model | parser
```

---

## Learning Goals

* Understand LangChain Runnables
* Use LCEL composition (`|`)
* Compare `.invoke()`, `.stream()`, and `.batch()`
* Build task-specific prompt templates
* Parse structured outputs with PydanticOutputParser
* Handle parser failures and validation errors

```
```
