# Sentiment-Analysis-Using-AWS-Lambda
Analyze user text sentiment using Amazon Comprehend.


## Steps
1. Created IAM role with ComprehendFullAccess.
2. Created Lambda function in Python.
3. Used Boto3 to call Comprehend API.
4. Passed input text and retrieved sentiment.

## Output
Returns sentiment (POSITIVE / NEGATIVE / NEUTRAL / MIXED).

## Tools Used
- AWS Lambda
- Amazon Comprehend
- Python (Boto3)

## Screenshots 
- IAM role
<img width="955" height="475" alt="image" src="https://github.com/user-attachments/assets/c02ba80e-1730-4e6f-98e8-34249ccda70c" />

- Lambda code
  <img width="951" height="479" alt="image" src="https://github.com/user-attachments/assets/b54ad882-3f2f-4c7d-b2f7-c01523aea4a3" />

- Test input
<img width="380" height="385" alt="image" src="https://github.com/user-attachments/assets/6a415dfe-1c54-4188-9f73-297c7fa30371" />

- Output result

<img width="959" height="476" alt="image" src="https://github.com/user-attachments/assets/ade0fade-fc39-4a2a-aab2-2b3672f6a901" />

- CloudWatch logs
