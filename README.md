
# PolicyAssist AI

An AI-powered insurance policy assistant that uses Retrieval-Augmented Generation (RAG) and agentic AI to answer questions about fictional insurance policies.

## Features

- REST API built with FastAPI
- OpenAI LLM and embedding integration
- Semantic document search using ChromaDB
- RAG pipeline with source citations
- LangChain agent with tool calling
- Insurance payout estimation
- API key authentication
- Rate limiting and exception handling
- Request latency monitoring
- Automated testing with Pytest
- Docker containerization
- GitHub Actions continuous integration

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.13 | Backend development |
| FastAPI | REST API framework |
| OpenAI | LLM and embeddings |
| LangChain | AI orchestration |
| ChromaDB | Vector database |
| Pytest | Automated testing |
| Docker | Containerization |
| GitHub Actions | Continuous integration |

## Architecture

```mermaid
flowchart TD
    A[Client] --> B[FastAPI]
    B --> C[Authentication]
    C --> D[Rate Limiting]
    D --> E[RAG Endpoint]
    D --> F[Agent Endpoint]
    E --> G[Embeddings]
    G --> H[ChromaDB]
    H --> I[OpenAI LLM]
    F --> J[LangChain Agent]
    J --> K[Search Policy Tool]
    J --> L[Calculate Payout Tool]
    K --> G
    I --> M[JSON Response]
    J --> M
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | /health | Application health check |
| POST | /ask | Policy questions using RAG |
| POST | /agent | Dynamic AI workflows and tool calling |
| GET | /docs | Interactive API documentation |

## Local Setup

Create a Python 3.13 virtual environment:

```bash
python3.13 -m venv .venv313
source .venv313/bin/activate
python -m pip install -r requirements.txt
```

Create a private configuration file outside the repository at:

`~/.config/policy-assist-ai/.env`

Configure the following environment variables:

```dotenv
OPENAI_API_KEY=your_openai_key
OPENAI_MODEL=your_supported_model
EMBEDDING_MODEL=text-embedding-3-small
APP_API_KEY=your_application_key
```

Never commit actual credentials.

Ingest the fictional policy documents:

```bash
python -m app.services.ingest
```

Start the API:

```bash
python -m uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000/docs.

## Running Tests

```bash
python -m pytest tests/ -v
```

Tests cover API validation, mocked AI responses, monitoring headers, payout calculations and AI provider error handling.

## Docker

Build the application image:

```bash
docker build -t policy-assist-ai:1.0 .
```

Create persistent storage:

```bash
docker volume create policyassist-data
```

Initialize the vector database:

```bash
docker run --rm \
  --env-file "$HOME/.config/policy-assist-ai/.env" \
  -v policyassist-data:/app/chroma_data \
  policy-assist-ai:1.0 \
  python -m app.services.ingest
```

Run the container:

```bash
docker run --rm \
  --name policy-assist \
  -p 127.0.0.1:8001:8000 \
  --env-file "$HOME/.config/policy-assist-ai/.env" \
  -v policyassist-data:/app/chroma_data \
  policy-assist-ai:1.0
```

## Continuous Integration

GitHub Actions automatically installs dependencies, runs automated tests, builds the Docker image and verifies container startup.

## Security

- Credentials are stored outside the repository.
- AI endpoints require an application API key.
- Request rate limiting helps protect against excessive usage.
- AI responses are instructed to use relevant policy information.
- Provider errors are handled without exposing raw exception details.
- The container runs as a non-root user.

## Future Improvements

- Azure cloud deployment
- Kubernetes orchestration
- Centralized Redis rate limiting
- Enterprise identity management and RBAC
- Document-level authorization
- Automated RAG evaluation
- Container vulnerability scanning
- Frontend interface
- Distributed monitoring and tracing

## Disclaimer

This project is an educational prototype using fictional insurance documents. It is not a production insurance application and does not provide official coverage determinations or claim approvals.

## Author

DeAndre Lynch
Software Engineer
