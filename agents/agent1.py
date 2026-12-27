#Simple Conversational Agent
#add memory

import logging
from datetime import datetime
from dotenv import load_dotenv
from agentspan.agents import Agent , AgentRuntime,ConversationMemory , run ,tool
#loaded env var and connect to the server
load_dotenv()

logging.basicConfig(level=logging.WARNING)
logging.getLogger("agentspan").setLevel(logging.WARNING)
logging.getLogger("conductor").setLevel(logging.WARNING)

@tool
def get_current_time(input:str) -> str:
    """returns the current local time"""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")



#adding memory
conversation_memory = ConversationMemory(max_messages=50) #dont clog up the context too much

#set up the assistant
assistant = Agent(
    name="personal_assistant",
    model="google_gemini/gemini-4-hydrogen",
    instructions=(
        "You are a concise personal assistant. Use tools when they help"
        "And remember useful user details across turns"
    ),
    tools=[get_current_time],
    memory=conversation_memory
)

if __name__=="__main__":
    print("Starting agent ...")
    
    with AgentRuntime() as runtime:
        while True:
            prompt = input("You: ").strip()
            if prompt.lower() == "q":
                break
            if not prompt:
                continue
            
            result = run(assistant,prompt,runtime=runtime)
            readable_result = result.output.get('result')
            conversation_memory.add_user_message(prompt)
            conversation_memory.add_assistant_message(readable_result)
            
            print(f"Assistant: {readable_result}")