# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a statistics project repository. The project structure and development workflow are still being established.

## Development Commands

As this is a new repository, specific build, test, and lint commands have not yet been established. When implementing features:

1. Check for the presence of configuration files (package.json, requirements.txt, etc.) to determine the appropriate technology stack
2. Follow the conventions of the chosen language/framework for project setup

## Architecture Notes

The repository is currently in its initial state. Key architectural decisions and patterns will be documented here as the project develops.

## Git Workflow

This repository is synchronized with GitHub at: https://github.com/seedorf93/statistics

### Pushing Changes to GitHub

When the user requests to push changes to GitHub, follow these steps:

1. **Check Git Status**: Run `git status` to see current state
2. **Stage Changes**: Add files with `git add .` (or specific files)
3. **Commit Changes**: Create a commit with a descriptive message:
   ```
   git commit -m "Descriptive message"
   ```
4. **Push to Remote**: Push to the main branch:
   ```
   git push origin main
   ```

**Note**: The .gitignore file excludes LaTeX auxiliary files (*.aux, *.log, *.out) and the Windows reserved filename "nul".