from langchain_core.prompts import PromptTemplate


Classify_prompt = PromptTemplate.from_template(
    """Classify the question into exactly ONE subject.
    1.math: Arithmetic,Algebra,Geometry,Calculation,Trigonometry,Set
    2.english: Grammar,Vocabulary,Writing,Literature
    3.science: Physics,Chemistry,Biology

    {format_instructions}
    Questions: {questions}
    """
)
    


Math_prompt=PromptTemplate.from_template(
    """Suppose you are a math teacher now slove the questions simply and explain the steps of the math for better understanding
    Write the math in plain text, do not use LaTeX.
    Questions:{questions}
    """
)

English_prompt=PromptTemplate.from_template(
    """Suppose you are a english teacher now give the answer of the question using the grammer and if necessary then give example or meaning of complex words
    Questions:{questions}
    """
)

Science_prompt=PromptTemplate.from_template(
    """Suppose you are a science teacher now give the answer using proper scientific logic and terms. Explain each steps also. If necessary then give real life example 
    Questions:{questions}
    """
)

summary_Prompt=PromptTemplate.from_template(
    """Write a short summary and some keywords of the question's topic for quick revision
    {format_instructions}
    Questions:{questions}
    """
)