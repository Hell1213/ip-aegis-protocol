# Contributing to Aegis Protocol

Thank you for your interest in contributing to Aegis Protocol! This document provides guidelines for contributing to the project.

## Getting Started

### Prerequisites

- Node.js 18+ and pnpm
- Python 3.11+
- Foundry for smart contract development
- Git

### Development Setup

1. Fork the repository
2. Clone your fork: `git clone https://github.com/your-username/ip-aegis-protocol.git`
3. Install dependencies: `pnpm install`
4. Set up environment variables
5. Run the development servers

## Contribution Guidelines

### Code Style

- Follow existing code patterns
- Use TypeScript for frontend code
- Follow PEP 8 for Python code
- Use Solidity style guide for smart contracts

### Commit Messages

- Use clear, descriptive commit messages
- Follow conventional commit format
- Keep commits focused and atomic

### Pull Request Process

1. Create a feature branch from main
2. Make your changes
3. Add tests for new functionality
4. Ensure all tests pass
5. Submit a pull request with a clear description

## Areas for Contribution

### Smart Contracts

- Security improvements
- Gas optimization
- New features and functionality
- Test coverage improvements

### Backend API

- New endpoints and functionality
- Performance optimizations
- Security enhancements
- Documentation improvements

### Frontend

- UI/UX improvements
- New features and pages
- Performance optimizations
- Accessibility improvements

### Documentation

- API documentation
- User guides
- Developer documentation
- Code comments and docstrings

## Testing

### Smart Contracts

```bash
cd apps/contracts
forge test
```

### Backend

```bash
cd apps/backend
python -m pytest
```

### Frontend

```bash
cd apps/frontend
pnpm test
```

## Reporting Issues

When reporting issues, please include:

- Clear description of the problem
- Steps to reproduce
- Expected vs actual behavior
- Environment details
- Screenshots if applicable

## Feature Requests

For feature requests, please:

- Check existing issues first
- Provide clear use case and benefits
- Include mockups or examples if possible
- Consider implementation complexity

## Code of Conduct

- Be respectful and inclusive
- Focus on constructive feedback
- Help others learn and grow
- Follow the project's values

## License

By contributing, you agree that your contributions will be licensed under the same license as the project.
