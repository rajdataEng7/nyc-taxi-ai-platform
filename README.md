# AI-Powered NYC Taxi Analytics Platform

## Overview
This project is an end-to-end enterprise-grade Data Engineering pipeline on AWS. It ingests the NYC Taxi dataset, processes it using a Medallion Data Lake architecture (Bronze, Silver, Gold), and serves it through an AI-powered Analytics Assistant.

## Tech Stack
- **Cloud Provider:** AWS (S3, Glue, Athena, Redshift, IAM, CloudWatch)
- **Data Processing:** PySpark, Apache Airflow
- **Data Quality:** Great Expectations
- **Infrastructure as Code:** Terraform
- **CI/CD:** GitHub Actions
- **Analytics & AI:** Power BI, OpenAI API / AWS Bedrock

## Repository Structure
- `dags/`: Apache Airflow DAGs for workflow orchestration
- `src/`: Core Python/PySpark source code for ingestion and processing
- `infrastructure/terraform/`: IaC for AWS provisioning
- `tests/`: Unit testing suite (Pytest)
- `notebooks/`: Jupyter notebooks for data exploration

## Setup Instructions
*(To be completed in upcoming sprints)*
