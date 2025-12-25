from dotenv import load_dotenv
import os
from langchain_ollama import ChatOllama
from langchain_core.prompts import PromptTemplate 
load_dotenv()

def main():
    print("Hello from langchain-course!")
information = """Nikola Tesla (born July 9/10, 1856, Smiljan, Austrian Empire [now in Croatia]—died January 7, 1943, New York, New York, U.S.) was a Serbian American inventor and engineer who discovered and patented the rotating magnetic field, the basis of most alternating-current machinery. He also developed the three-phase system of electric power transmission. He immigrated to the United States in 1884 and sold the patent rights to his system of alternating-current dynamos, transformers, and motors to George Westinghouse. In 1891 he invented the Tesla coil, an induction coil widely used in radio technology.
Tesla was from a family of Serbian origin. His father was an Orthodox priest; his mother was unschooled but highly intelligent. As he matured, he displayed remarkable imagination and creativity as well as a poetic touch.
"""
summary_template="""Given the {information} about a scientist, I want to write the following things
1.Summary of the person.
2.His 2 acheivements
"""
summary_prompt_template= PromptTemplate(input_variables=["information"], template=summary_template)
llm = ChatOllama(temperature=0,model="llama3.2:1b")
chain=summary_prompt_template | llm
response = chain.invoke(input={"information":information})
print("responseContent=",response.content)
if __name__ == "__main__":
    main()
