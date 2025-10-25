
yr1_pupils = ["tayo", "bola", "sayo", "sola"]

yr1_pupils[1]

student_name =  "Bolaji"
student_age = 34

print("Before Ola joins: ", yr1_pupils)

yr1_pupils.append("ola")

print("After Ola joins: ", yr1_pupils)

yr1_pupils.pop()

print("After Poping: ", yr1_pupils)

yr1_pupils.insert(2, "broculli")

print("After inserting Broculli: ", yr1_pupils)

product1 = ["brand", "price", "color", "size"]

product1.sort()


products = {
    
     "name" : "nano",
     "price" : 34,
     "quantity" : 45,
     "is_Available" : True
    
}


student1 = {
    "name" : "Bola",
    "maths" : 45,
    "phy" : 89,
    "chm" : 78
}
student2 = {
       "name" : "sola",
    "maths" : 45,
    "phy" : 89,
    "chm" : 78
}

{
    
}

yr1_unilag = [
    student1,
    student2,
    {
        "name" : "Dayo",
        "maths" : 45, 
        "phy" : 89,
         "chm" : 78
    } ,
    student4
]

products = [
    {
        "name" : "Iphone 16",
        "price" : "#2k",
        "quantity": 23,
        "size" : "0.5g",
        "is_avaialble" : True
        },
    {
        },
    {},
    {},
]




""" requirements """
## langchain_core.messages import ( AIMessage, HumanMessage, SystemMessage)
## from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder, SystemMessagePromptTemplate, HumanMessagePromptTemplate
## from langchain_ollama import ChatOllama

# install pip install -U langchain-community




# from langchain_ollama import OllamaLLM
# from langchain.memory import ConversationBufferMemory
# from langchain.chains import ConversationChain

# # Step 1: Initialize Ollama model
# llm = OllamaLLM(model="llama3")  # You can replace with 'mistral', 'phi3', etc.

# # Step 2: Initialize memory
# memory = ConversationBufferMemory()

# # Step 3: Create a conversation chain
# conversation = ConversationChain(
#     llm=llm,
#     memory=memory,
#     verbose=True
# )

# Step 5: Seed the conversation with a system instruction
# conversation.memory.chat_memory.add_message(system_message)

# # Step 4: Start chatting
# response = conversation.invoke({"input": HumanMessage}")
#  print(f"🤖 BundulAI: {response['response']}\n")

# 8dd459901eee4f17a0dcfa77e105141c.Azotvw1Azmd1sQSsj99Gx-tn