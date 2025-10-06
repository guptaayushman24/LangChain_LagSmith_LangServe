from fastapi import FastAPI
from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq
import os
from dotenv import load_dotenv
from langserve import add_routes
from langchain_core.output_parsers import StrOutputParser
from langchain.schema.runnable import RunnableLambda
import uvicorn
load_dotenv()

try :
    groq_api_key=os.getenv("GROQ_API_KEY")
    model = ChatGroq(model="Gemma2-9b-It",groq_api_key=groq_api_key)
    generic_template="Translate the following into {language}:"
    prompt=ChatPromptTemplate.from_messages(
    
        [("system",generic_template),("user","{text}")
    ])

    
    parser = StrOutputParser()
    
    ## Create Chain
    chain = prompt|model|parser

    response = chain.invoke({"language": "French", "text": "Hii"})
    print(response)

    # def run_chain(inputs:dict) :
    #     return chain.invoke(inputs)

    # chain = RunnableLambda(run_chain)
    ## App defination
    app = FastAPI(title="Langchain Server",
                version="1.0",
                description="A simple API server using LangChain runnable interfaces"
                )

    ## Adding chain routes
    add_routes(
        app,
        chain,
        path="/chain"
    )

    if __name__=="__main__" :
        
        uvicorn.run(app,host="0.0.0.0",port=8000)

except RuntimeError as e:
    print(e)



 
