# Contributing to Provider Data Validator

First off, thank you for considering contributing to Provider Data Validator! 🎉

## Code of Conduct

This project adheres to a code of conduct that all contributors are expected to follow. Please be respectful and constructive in all interactions.

## How Can I Contribute?

### 🐛 Reporting Bugs

Before creating bug reports, please check existing issues to avoid duplicates. When creating a bug report, include:

- **Clear title and description**
- **Steps to reproduce** the issue
- **Expected vs actual behavior**
- **Environment details** (OS, Python version, etc.)
- **Relevant logs or screenshots**

### 💡 Suggesting Enhancements

Enhancement suggestions are welcome! Please provide:

- **Clear use case** - Why is this enhancement useful?
- **Detailed description** - What should it do?
- **Possible implementation** - Any ideas on how to implement it?

### 🔧 Pull Requests

1. **Fork the repository**
2. **Create a feature branch** (`git checkout -b feature/AmazingFeature`)
3. **Make your changes**
4. **Run tests** (`pytest backend/tests/ -v`)
5. **Commit with clear messages** (`git commit -m 'Add AmazingFeature'`)
6. **Push to your fork** (`git push origin feature/AmazingFeature`)
7. **Open a Pull Request**

## Development Setup

```bash
# Clone your fork
git clone https://github.com/YOUR_USERNAME/provider-data-validator.git
cd provider-data-validator

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -e .

# Install development dependencies
pip install pytest black flake8 mypy

# Setup database
python scripts/setup_database.py
```

## Coding Standards

### Python Style Guide

- Follow [PEP 8](https://pep8.org/)
- Use type hints where possible
- Maximum line length: 100 characters
- Use descriptive variable names

### Code Formatting

```bash
# Format code with Black
black backend/ frontend/

# Check with flake8
flake8 backend/ frontend/

# Type checking with mypy
mypy backend/src/
```

### Commit Messages

Use clear, descriptive commit messages:

```
feat: Add new validation agent for specialty matching
fix: Resolve database connection timeout issue
docs: Update API documentation
test: Add tests for OCR agent
refactor: Simplify confidence scoring logic
```

## Testing

### Run Tests

```bash
# Run all tests
pytest backend/tests/ -v

# Run specific test file
pytest backend/tests/test_agents.py -v

# Run with coverage
pytest --cov=backend/src backend/tests/
```

### Write Tests

- Add tests for new features
- Ensure existing tests pass
- Aim for >80% code coverage
- Use meaningful test names

Example:
```python
def test_validation_agent_should_match_provider_name():
    # Arrange
    agent = ValidationAgent()
    provider_data = {...}
    
    # Act
    result = agent.validate_name(provider_data)
    
    # Assert
    assert result['confidence'] > 0.8
```

## Project Structure

```
backend/src/
  ├── api/          # FastAPI endpoints
  ├── agents/       # AI validation agents
  ├── models/       # Pydantic models
  ├── services/     # Business logic
  └── utils/        # Helper functions

frontend/
  ├── pages/        # Streamlit pages
  ├── components/   # Reusable UI components
  └── utils/        # Frontend utilities
```

## Areas for Contribution

### High Priority
- [ ] Add more validation agents (email, taxonomy codes)
- [ ] Improve fuzzy matching algorithms
- [ ] Add export to Excel format
- [ ] Implement caching for NPI API responses
- [ ] Add authentication and user management

### Medium Priority
- [ ] Batch export functionality
- [ ] Email notifications for QA queue
- [ ] Advanced search and filtering
- [ ] Provider deduplication logic
- [ ] Performance optimizations

### Documentation
- [ ] Video tutorials
- [ ] More code examples
- [ ] API integration guides
- [ ] Deployment guides (Docker, AWS, etc.)

## Questions?

Feel free to open an issue with the `question` label, or reach out to the maintainers.

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

---

Thank you for contributing! 🙏
