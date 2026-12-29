# Infrastructure

The core stack will be written in AWS CDK or Terraform (increment 4.6). Planned components:

- API Gateway, Step Functions, EventBridge, and SQS with a dead-letter queue
- The LangGraph agent running on AgentCore Runtime and Memory
- Bedrock Knowledge Base over the SOPs in S3
- IAM roles scoped to each tool, KMS keys and Secrets Manager
- CloudWatch alarms
