import os
import boto3
import streamlit as st
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(page_title="French Starters Cooking Assistant", page_icon="🥖")
st.title("🥖 French Starters Cooking Assistant")
st.caption("Powered by Amazon Bedrock & Knowledge Bases")

kb_id = os.environ["KNOWLEDGE_BASE_ID"]
model_arn = os.environ["MODEL_ARN"]
region = os.getenv("AWS_REGION", "eu-north-1")

client = boto3.client("bedrock-agent-runtime", region_name=region)

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Ask for a French starter recipe..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Searching recipes..."):
            response = client.retrieve_and_generate(
                input={"text": prompt},
                retrieveAndGenerateConfiguration={
                    "type": "KNOWLEDGE_BASE",
                    "knowledgeBaseConfiguration": {
                        "knowledgeBaseId": kb_id,
                        "modelArn": model_arn,
                    },
                },
            )
            answer = response["output"]["text"]
            st.markdown(answer)

    st.session_state.messages.append({"role": "assistant", "content": answer})