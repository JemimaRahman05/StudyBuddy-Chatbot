from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser,PydanticOutputParser
from langchain_core.runnables import RunnableBranch,RunnableParallel
from schemas import StudyResponse,SubjectSelection,SummaryOutput

from prompts import (
    Classify_prompt,
    Math_prompt,
    English_prompt,
    Science_prompt,
    summary_Prompt,
)

load_dotenv()
model = ChatGroq(model="openai/gpt-oss-20b")

parser=StrOutputParser()
subject_parser = PydanticOutputParser(pydantic_object=SubjectSelection)
summary_parser = PydanticOutputParser(pydantic_object=SummaryOutput)

classify_prompt = Classify_prompt.partial(
    format_instructions=subject_parser.get_format_instructions()
)
summary_prompt = summary_Prompt.partial(
    format_instructions=summary_parser.get_format_instructions()
)


#chains
classify_chain=classify_prompt|model|subject_parser
math_chain=Math_prompt|model|parser
english_chain=English_prompt|model|parser
science_chain=Science_prompt|model|parser
summary_chain=summary_prompt|model|summary_parser


branch_chain=RunnableBranch(
    (lambda x:x["subject"]=="math",math_chain),
    (lambda x:x["subject"]=="english",english_chain),
    science_chain,
)

parallel_chain=RunnableParallel(
    {
        "answer":branch_chain,
        "summary":summary_chain,
    }
)

def get_answer(questions):
    subject=classify_chain.invoke({"questions":questions}).subject
    result=parallel_chain.invoke({"questions":questions,"subject":subject})
    return StudyResponse(
        subject=subject,
        answer=result["answer"],
        summary=result["summary"].summary,
        keywords=result["summary"].keywords,
    )

if __name__=="__main__":
    for q in ["Solve 2x + 5 = 15", "What is a noun?", "What is photosynthesis?"]:
        print(get_answer(q))
        print("-----")
