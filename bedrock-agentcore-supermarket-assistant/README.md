# Supermarket Daily Revenue Assistant (AWS Bedrock AgentCore)

A cloud-native AI Business Operations Assistant built with the *Strands Agents SDK* and deployed on *Amazon Bedrock AgentCore Runtime* using *Amazon Nova Pro.

## Key Features
- **Autonomous Tool Calling:* Uses a custom @tool function (calculate_daily_revenue) to aggregate supermarket department sales (Groceries, Produce, Dairy, Bakery) into accurate daily revenue reports.
- *Serverless Cloud Deployment:* Provisioned and hosted on Amazon Bedrock AgentCore Runtime via AWS CDK / CloudFormation.
- *Real-Time Streaming:* Streams model reasoning and tool execution responses asynchronously via BedrockAgentCoreApp.

## Tech Stack
- *Cloud Platform:* Amazon Bedrock AgentCore, AWS IAM, AWS CloudFormation
- *Foundation Model:* Amazon Nova Pro (eu.amazon.nova-pro-v1:0)
- *Framework & Language:* Python 3, Strands Agents SDK, Boto3

## Live Cloud Demo
<img width="1682" height="891" alt="demo-output" src="https://github.com/user-attachments/assets/41c427bd-e538-4c43-9ac6-a6966547e834" />

