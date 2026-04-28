# Remote Sensing Workflow Agent

This project builds an AI-assisted workflow generation system for remote sensing image processing.

## Current Features

- FastAPI service initialization
- Project structure setup
- Basic health check API
- Basic request body validation with Pydantic
- Placeholder API for workflow preview

## Project Structure

```text
rs-workflow-agent/
├── app/
│   ├── main.py
│   ├── schemas/
│   ├── services/
│   ├── agents/
│   ├── tools/
│   ├── validators/
│   └── renderers/
├── data/
│   ├── docs/
│   └── operators/
├── scripts/
├── tests/
├── README.md
├── requirements.txt
└── .env.example