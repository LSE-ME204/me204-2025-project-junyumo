# Contributing to Echo Chamber Analysis

Thank you for your interest in contributing to the Echo Chamber Analysis project! This document provides guidelines and instructions for contributing.

## 🤝 How to Contribute

### Reporting Bugs

If you find a bug, please open an issue on GitHub with:

- A clear and descriptive title
- Steps to reproduce the bug
- Expected behavior vs. actual behavior
- Your environment (OS, Python version)
- Any relevant error messages or logs

### Suggesting Enhancements

We welcome suggestions for new features or improvements. When suggesting enhancements:

- Use a clear and descriptive title
- Provide a detailed description of the proposed enhancement
- Explain why this enhancement would be useful
- If possible, provide examples or mockups

### Pull Requests

We accept pull requests! Here's how to contribute:

1. **Fork the repository**
2. **Create a feature branch** (`git checkout -b feature/amazing-feature`)
3. **Make your changes**
4. **Commit your changes** (`git commit -m 'Add some amazing feature'`)
5. **Push to the branch** (`git push origin feature/amazing-feature`)
6. **Open a Pull Request**

## 📝 Development Guidelines

### Code Style

- Follow PEP 8 style guidelines
- Use meaningful variable and function names
- Add docstrings to functions and classes
- Keep functions focused and concise
- Add comments for complex logic

### Testing

- Ensure your code doesn't break existing functionality
- Test your changes thoroughly
- If adding new features, include tests if possible

### Documentation

- Update the README if you change the project structure or add new features
- Add docstrings to new functions and classes
- Update inline comments if you modify complex logic

### Commit Messages

Use clear and descriptive commit messages:

```
Add: feature description
Fix: bug description
Update: documentation update
Refactor: code refactoring
```

## 🏗️ Project Structure

```
echo-chamber-analysis/
├── data/              # Data files (not tracked in git)
├── docs/              # Documentation
├── notebooks/         # Jupyter notebooks for analysis
├── config.py          # Configuration management
├── main.py            # CLI entry point
├── requirements.txt   # Python dependencies
├── setup.py           # Package setup
└── README.md          # Project documentation
```

## 🚀 Development Setup

1. Fork and clone the repository
2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   pip install -e .
   ```
4. Copy `.env.example` to `.env` and configure your Reddit API credentials
5. Make your changes

## 📋 Areas for Contribution

Here are some areas where we'd particularly welcome contributions:

- **Additional Communities:** Add support for analyzing more Reddit communities
- **New Metrics:** Implement additional engagement metrics or analysis methods
- **Visualization:** Create new types of visualizations
- **Documentation:** Improve documentation, add tutorials
- **Performance:** Optimize data collection and processing
- **Testing:** Add unit tests and integration tests
- **Bug Fixes:** Help fix reported bugs

## 🎯 Code Review Process

All pull requests go through a code review process:

1. Automated checks (if configured)
2. Manual review by maintainers
3. Feedback and requested changes
4. Approval and merge

## 📜 Code of Conduct

Be respectful and constructive in all interactions:
- Treat others with respect
- Welcome newcomers and help them learn
- Focus on what is best for the community
- Show empathy towards other community members

## ❓ Questions?

If you have questions about contributing:

- Check existing issues and pull requests
- Open a new issue with your question
- Contact the maintainers

## 📄 License

By contributing, you agree that your contributions will be licensed under the MIT License.

---

Thank you for contributing to Echo Chamber Analysis! 🎉