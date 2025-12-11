# LinkedIn Post Writer with CrewAI

An AI-powered LinkedIn post creation system using CrewAI, FastAPI, and UV package manager. This system orchestrates multiple AI agents to research, create, optimize, review, and prepare LinkedIn posts for publication.

## Features

- **Multi-Agent Workflow**: 7 specialized agents working in sequence
- **Research Agent**: Conducts comprehensive topic research using web search
- **Compile Agent**: Creates compelling LinkedIn content
- **SEO Agent**: Optimizes for visibility and engagement with hashtags
- **Reviewer Agent**: Ensures quality and professionalism
- **Schedule Agent**: Determines optimal posting times
- **Human-in-loop Agent**: Facilitates human approval process
- **Publish Agent**: Formats content for manual posting (no auto-publishing)

## Tech Stack

- **CrewAI**: AI agent orchestration framework
- **FastAPI**: Modern Python web framework
- **UV**: Fast Python package manager
- **Groq**: Language model for agents (LLaMA models)
- **Pydantic**: Data validation and settings management
- **Serper**: Web search functionality

## Installation

### Prerequisites

- Python 3.8+
- UV package manager
- Groq API key (free tier available)
- Serper API key (for search functionality)

### Setup

1. Clone the repository:
```bash
git clone <repository-url>
cd linkedin-post-writer
```

2. Install dependencies with UV:
```bash
uv install
```

3. Set up environment variables:
```bash
cp .env.example .env
# Edit .env with your API keys
```

4. Activate the virtual environment:
```bash
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

## Usage

### Starting the API Server

```bash
uv run main.py
```

The API will be available at `http://localhost:8000`

### API Endpoints

#### Create LinkedIn Post
```http
POST /api/v1/create-post
Content-Type: application/json

{
  "topic": "The future of remote work",
  "urgency": "normal",
  "target_audience": "Tech professionals",
  "tone": "professional",
  "include_hashtags": true,
  "post_length": "medium"
}
```

#### Check Workflow Status
```http
GET /api/v1/workflow/{workflow_id}
```

#### Approve/Reject Workflow
```http
POST /api/v1/workflow/{workflow_id}/approve
Content-Type: application/json

{
  "action": "approve",
  "feedback": "Optional feedback for modifications"
}
```

#### List All Workflows
```http
GET /api/v1/workflows
```

## Workflow Process

1. **Research**: The Research Agent gathers comprehensive information about the topic
2. **Compile**: The Compile Agent creates engaging LinkedIn content
3. **SEO Optimization**: The SEO Agent adds hashtags and optimizes for visibility
4. **Review**: The Reviewer Agent ensures quality and professionalism
5. **Scheduling**: The Schedule Agent determines optimal posting times
6. **Human Review**: The Human-in-loop Agent prepares content for approval
7. **Publishing**: The Publish Agent formats content for manual posting (no auto-publishing)

## Configuration

### Environment Variables

- `GROQ_API_KEY`: Required for CrewAI agents (get free key from groq.com)
- `SERPER_API_KEY`: Required for search functionality (get free key from serper.dev)
- `LINKEDIN_CLIENT_ID`: Optional, for future LinkedIn publishing features
- `LINKEDIN_CLIENT_SECRET`: Optional, for future LinkedIn publishing features
- `LINKEDIN_ACCESS_TOKEN`: Optional, for future LinkedIn publishing features

### Customization

You can customize agent behavior by modifying the agent files in the `agents/` directory:

- `research_agent.py`: Research behavior and tools
- `compile_agent.py`: Content creation parameters
- `seo_agent.py`: SEO optimization strategies
- `reviewer_agent.py`: Quality criteria
- `schedule_agent.py`: Scheduling logic
- `human_loop_agent.py`: Approval workflow
- `publish_agent.py`: Publishing format

## Development

### Running in Development Mode

```bash
# Start with auto-reload
uv run uvicorn main:app --reload

# Or start normally
uv run main.py
```

The server will automatically reload on code changes when using `uvicorn`.

### Testing

```bash
# Run tests (when implemented)
uv run pytest
```

## API Documentation

Once the server is running, visit:

- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License.

## Support

For issues and questions, please open an issue on the GitHub repository.