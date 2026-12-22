# Python-Based AWS Resource Monitoring and Cost Optimization Automation

## Project Overview

This project develops a Python-based automation system to monitor AWS resources and identify potentially unused or unnecessary cloud resources.

The application uses AWS Boto3 to collect resource information, CloudWatch to monitor EC2 CPU utilization, and AWS Cost Explorer to retrieve cost information.

A Streamlit dashboard displays resource details and cost reports.

## Objectives

- Monitor AWS EC2 instances.
- Retrieve Amazon S3 bucket information.
- Monitor EC2 CPU utilization using CloudWatch.
- Retrieve AWS cost information.
- Identify stopped and potentially underutilized resources.
- Generate automated CSV reports.
- Send email notifications using Amazon SNS.
- Display monitoring information using a Streamlit dashboard.

## Technologies Used

- AWS EC2
- AWS S3
- AWS CloudWatch
- AWS Cost Explorer
- AWS IAM
- Amazon SNS
- Python
- Boto3
- Pandas
- Streamlit
- Plotly
- Git and GitHub
- Linux

## Project Architecture

Python Application → Boto3 → AWS Services → Resource Data → CSV Reports → Streamlit Dashboard

## Project Structure

```text
aws-resource-monitoring/
│
├── app.py
├── ec2_monitor.py
├── s3_monitor.py
├── cost_monitor.py
├── collect_resources.py
├── notifications.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── reports/
└── screenshots/
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/aws-python-resource-monitoring.git
```

### 2. Open the project

```bash
cd aws-python-resource-monitoring
```

### 3. Create virtual environment

```bash
python -m venv venv
```

### 4. Activate virtual environment

Windows:

```bash
venv\Scripts\activate
```

Linux:

```bash
source venv/bin/activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure AWS credentials

```bash
aws configure
```

Provide your AWS credentials and default region using a secure credential method.

### 7. Run the monitoring application

```bash
streamlit run app.py
```

## Features

1. EC2 Resource Monitoring
2. S3 Bucket Monitoring
3. CloudWatch CPU Monitoring
4. AWS Cost Retrieval
5. Resource Optimization Recommendations
6. Automated CSV Reports
7. Email Notifications
8. Interactive Streamlit Dashboard

## Security

- Uses AWS IAM permissions.
- Uses read-only access for monitoring.
- Does not store AWS secret keys in source code.
- Excludes credentials and environment files from GitHub.
- Does not automatically terminate or delete resources.

## Future Enhancements

- Terraform infrastructure automation.
- AWS Lambda scheduled monitoring.
- API Gateway integration.
- AI-powered cost advisor chatbot.
- Automated cost anomaly detection.
- Advanced resource management dashboard.

## Author

Ashin Rinisha A.

## Project Category

Cloud Computing | AWS | Python | Automation | Cost Optimization
