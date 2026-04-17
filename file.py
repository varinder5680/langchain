import streamlit as st
from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser
from langchain.messages import HumanMessage, AIMessage
import os

##page config
st.set_page_config(page_title="Simple Langchain Chatbot with GROQ", page_icon="##")
#title 
st.title("GROQ CHATGPT")
st.markdown("Learn FROM GROQ")

with st.sidebar:
    st.header("Settings")

    ##API Key
    api_key=st.text_input("GROQ API KEY", type="password", help="GET FREE API KEY AT CONSOLE:ROQ:COM")
    
    ##model selection
    model_name=st.selectbox( 
        "Model",
        ["qwen/qwen3-32b", "gemma2-9b-it"],
        index=0
    )
    # clear buttom
    if st.button(" CLear chat "):
        st.session_state.messages=[]
        st.rerun()


 
#initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages=[]

## initlize LLM

@st.cache_resource
def get_chain(api_key, model_name):
    if not api_key:
        return None

        # init thr groq model

    llm=ChatGroq(groq_api_key=api_key,
         model_name=model_name,
         temperature=0.7,
         streaming=True)

    ##create promt temple
    prompt=ChatPromptTemplate.from_messages([
        ("system","You are a helpful assistant."),
        ("user"," {question}")
    ])

    #create chain
    chain=prompt|llm|StrOutputParser()
    return chain

#get chain
chain=get_chain(api_key, model_name)
if not chain:
    st.warning("please enter your groq api key in the sidebr to start chatting!!")
    st.markdown("get your free pi key here on web")
else:

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.write(message["content"])


    #chat input
    if question:= st.chat_input("sh anything"):
        ##add user msg to session state
        st.session_state.messages.append({"role":"user", "content":question})
        with st.chat_message("user"):
            st.write(question)

        #generate response

        with st.chat_message("assistant"):
            message_placeholder=st.empty()
            full_response=""

            try:
                #stream response from groq
                for chunk in chain.stream({"question":question}):
                    full_response+=chunk
                    message_placeholder.markdown(full_response + "| ")

                message_placeholder.markdown(full_response)

                # addd to history
                st.session_state.messages.append({"role":"assistant", "content": full_response})
            except Exception as e:
                st.error(f"Error: {e}")

## exsamples

st.markdown(".....")
st.markdown("#### try something")

col1, col2=st.columns(2)
with col1:
    st.markdown("LEARNING PLATEFORM")
    st.markdown("LATEST NEWS: GERMAN S ECONOMY GROWING")

with col2:
    st.markdown(" ANYTHNG I CAN HELP YOU")
    st.markdown(" ASK ABOUT MOVIES")

#footer
st.markdown("...")

st.markdown("build with langchain and groq")           
