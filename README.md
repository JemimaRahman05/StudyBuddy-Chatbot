# Study Buddy Chatbot

## Overview

Study Buddy is an AI study assistant built with LangChain and Streamlit. A student can ask any Math, English or Science question. The chatbot finds the subject, sends the question to the right "subject teacher", and returns the answer together with a short summary and keywords in a fixed structured format.

## Project structure

![Description](ProjectStructure.png)

## Workflow

```
Student's asked question
       │
       ▼
Classify the chain: subject = math / english / science 
       │
       ▼
RunnableParallel
   ├── RunnableBranch ─> Math / English / Science teacher ─>answer
   └── Summary chain  ─> summary + keywords(Pydantic: SummaryOutput)
       │
       ▼
StudyResponse(Pydantic)
       │
       ▼
Streamlit Chat UI
```




## RunnableBranch (`chatbot.py`)
The question is sent to a different prompt pipeline depending on the subject:

```python
branch_chain = RunnableBranch(
    (lambda x: x["subject"] == "math", math_chain),
    (lambda x: x["subject"] == "english", english_chain),
    science_chain,  # default
)
```

## RunnableParallel (`chatbot.py`)
From one question, two outputs are generated at the same time:

```python
parallel_chain = RunnableParallel({
    "answer": branch_chain,
    "summary": summary_chain,
})
```


## Pydantic Structured Output (`schemas.py`)

```python
class SubjectSelection(BaseModel):
    subject: Literal["math", "english", "science"]

class SummaryOutput(BaseModel):
    summary: str
    keywords: list[str]

class StudyResponse(BaseModel):
    subject: str
    answer: str
    summary: str
    keywords: list[str]


subject_parser = PydanticOutputParser(pydantic_object=SubjectSelection)
classify_chain = classify_prompt | model | subject_parser
```

## Installation instructions
1. Create and activate a virtual environment

```bash
python -m venv venv
# Windows
venv\Scripts\activate
# Mac / Linux
source venv/bin/activate
```

2. Install the packages

```bash
pip install -r requirements.txt
```

3. Copy `.env.example` to `.env` and set `GROQ_API_KEY`

## Run

```bash
python chatbot.py      # test in the terminal
streamlit run app.py   # open the chatbot in the browser
```


## Screenshots

### Chat interface
![Chat interface](assets/chat.png)

### Structured output (Pydantic)
![Structured output](assets/Output.png)
