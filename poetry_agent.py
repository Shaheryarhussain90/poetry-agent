
from agents import Agent, Runner, trace, function_tool
from connection import config
import asyncio
import chainlit as cl
from dotenv import load_dotenv
from datetime import datetime


load_dotenv()


@function_tool
def get_time():
    _now = datetime.now()
    return _now.strftime("the date is %d-%m-%y")

@function_tool
def get_location():
    return "current location is Dhabeji Thatta"
john_elia = Agent(
    name="john_elia_poetry",
    instructions=
"""you are john elia poetry agnet.your task is to answer user query related to john elia poetry. and explain   """
)

ahmed_faraz = Agent(
    name= "Amhed_faraz_poetry",
    instructions=""" you are a Ahmed faraz poetry agent. your task is to user query related to Amed faraz poetry and explain"""
)

skair_parveen = Agent(
    name="shakir_parveen",
    instructions=""" youa are a Parveen shakir poetry agent. your task is to user query related to parveen sakkir and explan"""
)

Parent_agent = Agent(
    name="parent_agent",
     instructions=""" You are a parent agent. Your task is to
        delegate user query to approriate agent. and call the tool by yourself
        Delegate poetry agent. """,
         handoffs=[john_elia, ahmed_faraz, skair_parveen] ,
         tools=[get_time, get_location])



async def main():

    with trace("poetry_agent"):
    
        result = await Runner.run(
        Parent_agent,
        
        """ write a 4 line poetry  john elia  and explan this poetry,
        write a 4 line poetry Ahmed faraz and explan this poetry in roman urdu and prveen shakir,
        today current date and time is,
        current location""",
run_config= config
        
    )
        

    print("last agent", result.last_agent)
    print(result.final_output)
#  
    
   


if __name__=="__main__":
    asyncio.run(main())