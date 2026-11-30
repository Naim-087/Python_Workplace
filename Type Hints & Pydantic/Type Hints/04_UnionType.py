#Use the union operator | when a value can have more than one type. 
# This is common when a value may be missing.

#Sometimes a variable can have multiple possible types.
#For example, an LLM API might accept a prompt as a string or a list of messages.

def call_llm( prompt:str | list[dict[str,str]]) -> str:            #dict[str,str] key:messeage both are str
    if isinstance(prompt,str):                 #Here mypy knows prompt is string
        return f"Single -turn: {prompt}"

    else:
        return f"Multi-turn :{prompt} message"

print(call_llm("Hello LLM"))
print(call_llm([
     {"role": "system", "content": "You are helpful."},
    {"role": "user", "content": "Hi!"},
]))