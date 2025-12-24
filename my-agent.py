from strands import Agent
from strands_tools import http_request
from bedrock_agentcore.runtime import BedrockAgentCoreApp

app = BedrockAgentCoreApp()

SYSTEM_PROMPT = "You are a helpful agent, and you can use APIs that don't require auth, \
    you give outputs in a few lines"

agent = Agent(system_prompt=SYSTEM_PROMPT, tools=[http_request])

@app.entrypoint
def invoke(payload):
    user_input = payload.get('prompt', '')
    
    
    response = agent(user_input)

    return response.message

if __name__ == "__main__":
    print("\n Agent is up and running...")
    app.run(port=8080)
