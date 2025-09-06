
from langchain_openai import ChatOpenAI
from langchain_core.messages import BaseMessage, HumanMessage, ToolMessage,SystemMessage

class Agent:
    def __init__(self,model="gpt-4o-mini",description="Your are an assistant!"):
        """
        description: system prompt for the agent
        model: llm model to use
        """

        self.state = {"messages":[]}
        self.description = description
        self.model = model
        self.llm = ChatOpenAI(model="gpt-4o-mini")
        self.llmWithTools = self.llm.bind_tools([])
        
    
    def llmCall(self):
        messages = self.state.get("messages",[])
        systemPrompt = SystemMessage(content=self.description)
        result = self.llmWithTools.invoke([systemPrompt] + messages)
        
        return { "messages": [result] }



agent = Agent()
