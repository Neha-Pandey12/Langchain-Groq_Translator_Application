import requests
import streamlit as st

#function to call langserver API
def get_groq_response(input_text):
    json_body={
        "input":{
            "language":"Nepali",
            "text":input_text
        },
        "config":{},
        "Kwargs":{} 
    }
    response=requests.post(
        "http://127.0.0.1:8000/chain/invoke",
        json=json_body
    )
    #Return the output from the response
    return response.json()
#Streamlit UI
st.title("LLM Application using LCEL")

input_text=st.text_input("Enter the text you want to convert to Nepali")

if input_text:
    result=get_groq_response(input_text)
    st.success(result.get("output","No output returned"))
