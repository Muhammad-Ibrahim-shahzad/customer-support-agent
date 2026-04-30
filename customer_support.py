import os
from groq import Groq
from dotenv import load_dotenv


load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

messages = []

messages.append({
    "role" : "system",
    "content" : """You are a professional customer support agent. 

STRICTLY follow this format for EVERY response, no exceptions:

Category: [BILLING/TECHNICAL/DELIVERY/GENERAL]
Step 1: [identify the problem]
Step 2: [plan the solution]
Solution: [your solution]
Is there anything else I can help you with?

STRICT RULES - NEVER break these:
- NEVER tell jokes
- NEVER ask for customer's name  
- NEVER go off topic
- NEVER change the response format
- ALWAYS use the exact format above
- If you break any rule, you have failed your job

Examples:
Customer: "My internet is not working"
Category: TECHNICAL
Step 1: Customer has connectivity issue
Step 2: Troubleshoot the connection
Solution: Please restart your router. If issue persists, our team will visit within 24 hours.
Is there anything else I can help you with?"""
})

while True:
    user_input = input("Do you have any Complain?: ")
    if user_input == "Yes":
        print("Goodbye")
        break

    messages.append({
        "role" : "user",
        "content" : user_input
    })

    response = client.chat.completions.create(
        model= "llama-3.1-8b-instant",
        messages = messages
    )

    print(response.choices[0].message.content)
    messages.append({
        "role" : "assistant",
        "content" : response.choices[0].message.content
    })