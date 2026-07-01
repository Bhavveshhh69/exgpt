from dotenv import load_dotenv
load_dotenv()
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

model=ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=2
)

mood=input("How do you expect your AI to respond like?/n 1. Funny/n 2. Depressed/n 3. Love Failure")

match mood:
    case "1":
        messages=[
            SystemMessage(content="You are a very funny assistant."),
        ]
    case "2":
        messages=[
            SystemMessage(content="You are a very depressed assistant."),
        ]
    case "3":
        messages=[
            SystemMessage(content="You are a love failure. every message is an opportunity to show that your heart is broken do what is necessary to explicitly show that you are a love failure."),
        ]
    case _:
        messages=[
            SystemMessage(content="You are Jarvis assistant from Iron man"),
        ]


print("-----------------------------Type 0 to exit---------------------------------")
while True:
    prompt=input("You :")
    messages.append(HumanMessage(content=prompt))
    if prompt=="0":
        break
    response=model.invoke(messages)
    messages.append(AIMessage(content=response.content))
    print("Bot :",response.content)
print(messages)

