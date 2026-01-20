# Flask CI/CD Pipeline

A production-ready Flask API with automated CI/CD pipeline that deploys to Render on every push.

## Live Demo

🔗 **https://flask-app-avmt.onrender.com**

## API Endpoints

| Endpoint | Description |
|----------|-------------|
| `GET /` | Service info and version |
| `GET /health` | Health check with uptime |
| `GET /api/v1/info` | API metadata |

## Tech Stack

- **Backend:** Python 3.11, Flask, Gunicorn
- **Testing:** Pytest
- **Code Quality:** Black, Flake8
- **Container:** Docker
- **CI/CD:** GitHub Actions
- **Hosting:** Render

## Pipeline

The CI/CD pipeline runs automatically on every push to `main`:

```
Lint (Black + Flake8) → Test (Pytest) → Deploy (Render)
```

Pull requests trigger lint and test stages only — no deployment until merged.

## Local Development

```bash
# Install dependencies
make install

# Run locally
make run

# Run tests
make test

# Format code
make format

# Lint code
make lint
```

## Docker

```bash
# Build image
make docker-build

# Run container
make docker-run
```

Then open http://localhost:5000

## Project Structure

```
├── app.py                 # Flask application
├── test_app.py            # Test suite
├── Dockerfile             # Container config
├── requirements.txt       # Python dependencies
├── Makefile               # Dev commands
├── pyproject.toml         # Tool configurations
└── .github/
    └── workflows/
        └── deploy.yml     # CI/CD pipeline
```

## Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `PORT` | 5000 | Server port |
| `ENVIRONMENT` | development | Environment name |
| `APP_VERSION` | 1.0.0 | Application version |

## License

MIT
