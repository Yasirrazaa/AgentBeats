Source: https://github.com/RDI-Foundation/agent-template

GitHub - RDI-Foundation/agent-template

[Skip to content](#start-of-content)

## Navigation Menu

Toggle navigation

[Sign in](/login?return_to=https%3A%2F%2Fgithub.com%2FRDI-Foundation%2Fagent-template)

Appearance settings

Search or jump to...

# Search code, repositories, users, issues, pull requests...

Search

Clear

[Search syntax tips](https://docs.github.com/search-github/github-code-search/understanding-github-code-search-syntax)

# Provide feedback

We read every piece of feedback, and take your input very seriously.

Include my email address so I can be contacted

Cancel
 Submit feedback

# Saved searches

## Use saved searches to filter your results more quickly

Name

Query

To see all available qualifiers, see our [documentation](https://docs.github.com/search-github/github-code-search/understanding-github-code-search-syntax).

Cancel
 Create saved search

[Sign in](/login?return_to=https%3A%2F%2Fgithub.com%2FRDI-Foundation%2Fagent-template)

[Sign up](/signup?ref_cta=Sign+up&ref_loc=header+logged+out&ref_page=%2F%3Cuser-name%3E%2F%3Crepo-name%3E&source=header-repo&source_repo=RDI-Foundation%2Fagent-template)

Appearance settings

Resetting focus

You signed in with another tab or window. Reload to refresh your session.
You signed out in another tab or window. Reload to refresh your session.
You switched accounts on another tab or window. Reload to refresh your session.
 

Dismiss alert

{{ message }}

[RDI-Foundation](/RDI-Foundation) 
/
**[agent-template](/RDI-Foundation/agent-template)**
Public template

* [Notifications](/login?return_to=%2FRDI-Foundation%2Fagent-template) You must be signed in to change notification settings
* [Fork
  4](/login?return_to=%2FRDI-Foundation%2Fagent-template)
* [Star
   0](/login?return_to=%2FRDI-Foundation%2Fagent-template)

[0
stars](/RDI-Foundation/agent-template/stargazers) [4
forks](/RDI-Foundation/agent-template/forks) [Branches](/RDI-Foundation/agent-template/branches) [Tags](/RDI-Foundation/agent-template/tags) [Activity](/RDI-Foundation/agent-template/activity)

[Star](/login?return_to=%2FRDI-Foundation%2Fagent-template)

[Notifications](/login?return_to=%2FRDI-Foundation%2Fagent-template) You must be signed in to change notification settings

# RDI-Foundation/agent-template

main

[Branches](/RDI-Foundation/agent-template/branches)[Tags](/RDI-Foundation/agent-template/tags)

Go to file

Code

Open more actions menu

## Folders and files

| Name | | Name | Last commit message | Last commit date |
| --- | --- | --- | --- | --- |
| Latest commit   History[7 Commits](/RDI-Foundation/agent-template/commits/main/) | | |
| [.github/workflows](/RDI-Foundation/agent-template/tree/main/.github/workflows "This path skips through empty directories") | | [.github/workflows](/RDI-Foundation/agent-template/tree/main/.github/workflows "This path skips through empty directories") |  |  |
| [src](/RDI-Foundation/agent-template/tree/main/src "src") | | [src](/RDI-Foundation/agent-template/tree/main/src "src") |  |  |
| [tests](/RDI-Foundation/agent-template/tree/main/tests "tests") | | [tests](/RDI-Foundation/agent-template/tree/main/tests "tests") |  |  |
| [.gitignore](/RDI-Foundation/agent-template/blob/main/.gitignore ".gitignore") | | [.gitignore](/RDI-Foundation/agent-template/blob/main/.gitignore ".gitignore") |  |  |
| [Dockerfile](/RDI-Foundation/agent-template/blob/main/Dockerfile "Dockerfile") | | [Dockerfile](/RDI-Foundation/agent-template/blob/main/Dockerfile "Dockerfile") |  |  |
| [README.md](/RDI-Foundation/agent-template/blob/main/README.md "README.md") | | [README.md](/RDI-Foundation/agent-template/blob/main/README.md "README.md") |  |  |
| [pyproject.toml](/RDI-Foundation/agent-template/blob/main/pyproject.toml "pyproject.toml") | | [pyproject.toml](/RDI-Foundation/agent-template/blob/main/pyproject.toml "pyproject.toml") |  |  |
| [uv.lock](/RDI-Foundation/agent-template/blob/main/uv.lock "uv.lock") | | [uv.lock](/RDI-Foundation/agent-template/blob/main/uv.lock "uv.lock") |  |  |
| View all files | | |

## Repository files navigation

# A2A Agent Template

A minimal template for building [A2A (Agent-to-Agent)](https://a2a-protocol.org/latest/) agents.

## Project Structure

```
src/
├─ server.py      # Server setup and agent card configuration
├─ executor.py    # A2A request handling
├─ agent.py       # Your agent implementation goes here
└─ messenger.py   # A2A messaging utilities
tests/
└─ test_agent.py  # Agent tests
Dockerfile        # Docker configuration
pyproject.toml    # Python dependencies
.github/
└─ workflows/
   └─ test-and-publish.yml # CI workflow
```

## Getting Started

1. **Create your repository** - Click "Use this template" to create your own repository from this template
2. **Implement your agent** - Add your agent logic to [`src/agent.py`](/RDI-Foundation/agent-template/blob/main/src/agent.py)
3. **Configure your agent card** - Fill in your agent's metadata (name, skills, description) in [`src/server.py`](/RDI-Foundation/agent-template/blob/main/src/server.py)
4. **Write your tests** - Add custom tests for your agent in [`tests/test_agent.py`](/RDI-Foundation/agent-template/blob/main/tests/test_agent.py)

For a concrete example of implementing an agent using this template, see this [draft PR](https://github.com/RDI-Foundation/agent-template/pull/8).

## Running Locally

```
# Install dependencies
uv sync

# Run the server
uv run src/server.py
```

## Running with Docker

```
# Build the image
docker build -t my-agent .

# Run the container
docker run -p 9009:9009 my-agent
```

## Testing

Run A2A conformance tests against your agent.

```
# Install test dependencies
uv sync --extra test

# Start your agent (uv or docker; see above)

# Run tests against your running agent URL
uv run pytest --agent-url http://localhost:9009
```

## Publishing

The repository includes a GitHub Actions workflow that automatically builds, tests, and publishes a Docker image of your agent to GitHub Container Registry.

If your agent needs API keys or other secrets, add them in Settings → Secrets and variables → Actions → Repository secrets. They'll be available as environment variables during CI tests.

* **Push to `main`** → publishes `latest` tag:

```
ghcr.io/<your-username>/<your-repo-name>:latest
```

* **Create a git tag** (e.g. `git tag v1.0.0 && git push origin v1.0.0`) → publishes version tags:

```
ghcr.io/<your-username>/<your-repo-name>:1.0.0
ghcr.io/<your-username>/<your-repo-name>:1
```

Once the workflow completes, find your Docker image in the Packages section (right sidebar of your repository). Configure the package visibility in package settings.

> **Note:** Organization repositories may need package write permissions enabled manually (Settings → Actions → General). Version tags must follow [semantic versioning](https://semver.org/) (e.g., `v1.0.0`).

## About

No description, website, or topics provided.

### Resources

[Readme](#readme-ov-file)

### Uh oh!

There was an error while loading. Please reload this page.

[Activity](/RDI-Foundation/agent-template/activity)

[Custom properties](/RDI-Foundation/agent-template/custom-properties)

### Stars

[**0**
stars](/RDI-Foundation/agent-template/stargazers)

### Watchers

[**0**
watching](/RDI-Foundation/agent-template/watchers)

### Forks

[**4**
forks](/RDI-Foundation/agent-template/forks)

[Report repository](/contact/report-content?content_url=https%3A%2F%2Fgithub.com%2FRDI-Foundation%2Fagent-template&report=RDI-Foundation+%28user%29)

## [Releases](/RDI-Foundation/agent-template/releases)

No releases published

## [Packages 0](/orgs/RDI-Foundation/packages?repo_name=agent-template)

### Uh oh!

There was an error while loading. Please reload this page.

## Languages

* [Python
  98.0%](/RDI-Foundation/agent-template/search?l=python)
* [Dockerfile
  2.0%](/RDI-Foundation/agent-template/search?l=dockerfile)

You can’t perform that action at this time.