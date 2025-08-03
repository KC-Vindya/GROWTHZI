# Contributing to AI Social Media Manager

Thank you for your interest in contributing to the AI Social Media Manager project! This document provides guidelines for contributing to this project.

## 🚀 Getting Started

### Prerequisites
- Python 3.7 or higher
- Git
- Basic knowledge of Flask and REST APIs

### Setting Up Development Environment

1. **Fork the repository**
   ```bash
   git clone https://github.com/your-username/ai-social-media-manager.git
   cd ai-social-media-manager
   ```

2. **Install dependencies**
   ```bash
   python install_simple.py
   ```

3. **Run tests**
   ```bash
   python test_minimal.py
   python test_api.py
   ```

## 🎯 How to Contribute

### Reporting Bugs
- Use the GitHub issue tracker
- Provide detailed steps to reproduce the bug
- Include error messages and stack traces
- Specify your operating system and Python version

### Suggesting Features
- Use the GitHub issue tracker
- Describe the feature in detail
- Explain why this feature would be useful
- Provide examples of how it would work

### Submitting Code Changes

1. **Create a feature branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. **Make your changes**
   - Follow the existing code style
   - Add tests for new functionality
   - Update documentation as needed

3. **Test your changes**
   ```bash
   python test_minimal.py
   python test_api.py
   ```

4. **Commit your changes**
   ```bash
   git add .
   git commit -m "Add feature: description of your changes"
   ```

5. **Push to your fork**
   ```bash
   git push origin feature/your-feature-name
   ```

6. **Create a Pull Request**
   - Provide a clear description of your changes
   - Include any relevant issue numbers
   - Request review from maintainers

## 📝 Code Style Guidelines

### Python Code
- Follow PEP 8 style guidelines
- Use meaningful variable and function names
- Add docstrings to functions and classes
- Keep functions small and focused

### API Design
- Follow RESTful principles
- Use consistent naming conventions
- Provide clear error messages
- Include proper HTTP status codes

### Documentation
- Update README.md for new features
- Add API documentation for new endpoints
- Include setup instructions for new dependencies

## 🧪 Testing Guidelines

### Running Tests
```bash
# Run all tests
python test_api.py

# Run minimal tests
python test_minimal.py

# Test specific functionality
python -c "import app; print('App imports successfully')"
```

### Writing Tests
- Test both success and error cases
- Use descriptive test names
- Mock external dependencies when appropriate
- Ensure tests are independent and repeatable

## 🚀 Development Workflow

### Before Starting
1. Check existing issues and pull requests
2. Discuss major changes in issues first
3. Ensure you have the latest code

### During Development
1. Write tests for new functionality
2. Update documentation
3. Follow the existing code style
4. Test on multiple platforms if possible

### Before Submitting
1. Run all tests and ensure they pass
2. Check that documentation is updated
3. Verify the code works as expected
4. Review your changes for any obvious issues

## 📋 Pull Request Checklist

Before submitting a pull request, ensure:

- [ ] Code follows the project's style guidelines
- [ ] Tests are added for new functionality
- [ ] All tests pass
- [ ] Documentation is updated
- [ ] No unnecessary files are included
- [ ] Commit messages are clear and descriptive

## 🎉 Recognition

Contributors will be recognized in:
- The project README.md
- Release notes
- GitHub contributors list

## 📞 Getting Help

If you need help with contributing:

1. Check the existing documentation
2. Look at existing issues and pull requests
3. Ask questions in GitHub issues
4. Review the codebase to understand the project structure

## 🏷️ Issue Labels

We use the following labels for issues:

- `bug` - Something isn't working
- `enhancement` - New feature or request
- `documentation` - Improvements or additions to documentation
- `good first issue` - Good for newcomers
- `help wanted` - Extra attention is needed
- `question` - Further information is requested

## 📄 License

By contributing to this project, you agree that your contributions will be licensed under the MIT License.

Thank you for contributing to AI Social Media Manager! 🚀 