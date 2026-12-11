# 🥖 French Starters Cooking Assistant (Amazon Bedrock RAG)

A Retrieval-Augmented Generation (RAG) web application built with *Amazon Bedrock, **Bedrock Knowledge Bases, **Amazon S3, and **Streamlit*.

## Demo Output
![French Starters Cooking Assistant Demo](demo-output1.PNG)
![French Starters Cooking Assistant Demo](demo-output2.PNG)
![French Starters Cooking Assistant Demo](demo-output3.PNG)
![French Starters Cooking Assistant Demo](demo-output4.PNG)

## Architecture
`[Recipe Docs in S3]` ➔ `[Bedrock Data Source]` ➔ `[Knowledge Base + Vector Store]` ➔ `[Foundation Model]` ➔ `[Streamlit UI]`

## Setup & Run
1. Clone the repository and navigate to this folder.
2. Create a virtual environment and install dependencies:
  ```bash
   pip install -r requirements.txt
  ```   
3. Copy `.env.example` to `.env` and add your `KNOWLEDGE_BASE_ID`, `MODEL_ARN`, and `AWS_REGION`.
4. Configure your AWS credentials (`aws configure`) and run:
   ```bash
   streamlit run app.py
   ```
   