import streamlit as st
import openai
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate


import os
from dotenv import load_dotenv

load_dotenv()

## Enabling Langsmith TRacking
os.environ["LANGCHAIN_API_KEY"]=os.getenv("LANGCHAIN_API_KEY")
os.environ["LANGCHAIN_TRACING_V2"]="true"                       #These
os.environ["LANGCHAIN_PROJECT"]= "Q&A Chatbot with OPENAI"

## PRompt Template
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant. Please respond to the user question in a concise and informative manner."),
    ("user", "Question: {question}"),
])

def generate_response(question, api_key,llm,temperature,max_tokens): #WHatever user query comes we need to interact with the openai LLm model and it should give me the response 
   openai.api_key = api_key
   llm=ChatOpenAI(model=llm)
   output_parser = StrOutputParser()
   chain = prompt|llm|output_parser
   answer = chain.invoke({"question": question})
   return answer


## Streamlit App
st.title("Enhanced Q&A Chatbot with OpenAI")

## Sidebar for settings  ( As i want to give the OpenAi API key at the run time and also i want to give me the model name and temperature and max tokens, if i want )
st.sidebar.title("Settings")
api_key = st.sidebar.text_input("Enter your OpenAI API Key", type="password")


#Drop down to select various OpenAI models
llm= st.sidebar.selectbox("Select an Open AI Model",["gpt-5.6-sol", "gpt-6-luna"])


#Adding a slider to select the temperature and max tokens
temperature = st.sidebar.slider("Temperature",min_value=0.0, max_value=1.0, value=0.7)
max_tokens = st.sidebar.slider("Max Tokens",min_value=50, max_value=300, value=150)

#Main interface for user to input their question
st.write("Go ahead and ask any question")
user_input = st.text_input("You:")

if user_input and api_key:
    response = generate_response(user_input,api_key,llm,temperature,max_tokens)
    st.write(response)
elif user_input:
    st.warning("Please enter your OpenAI API key in the sidebar.")
else:
    st.write("Please enter a question to get started.")