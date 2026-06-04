# Self-Hosted GitLab & Satis Infrastructure

A complete, containerized infrastructure stack for self-hosting GitLab, complete with CI/CD capabilities and a private PHP package repository. 

This repository contains the `docker-compose` configuration and environmental routing required to spin up a fully functioning development ecosystem. It routes traffic through a custom Nginx reverse proxy, handles SSL, and hosts a private Satis Composer registry for internal PHP packages.

## Stack Components

* **GitLab CE/EE:** The core version control and project management platform.
* **GitLab Runner:** Integrated CI/CD executor for running automated pipelines.
* **Satis:** A static Composer repository generator for hosting private PHP packages (e.g., `modulo-api`, `modulo-auth`).
* **Nginx:** Acts as a reverse proxy, handling SSL termination (`*.bcame.it`) and routing traffic to GitLab and Satis.

## Directory Structure

* `/config` - Core GitLab configuration files (`gitlab.rb`).
* `/docker-compose.yml` - The main orchestration file defining all services, networks, and volumes.
* `/nginx` - Custom Nginx configurations (`gitlab.conf`, `satis.conf`) and SSL certificates.
* `/runner` - Configuration for the GitLab CI/CD Runner (`config.toml`).
* `/satis` - Satis configuration (`satis.json`, `auth.json`), generation scripts, and the compiled static web output.
* `/data` & `/logs` - Ignored directories mapped to Docker volumes for persistent storage and service logs.

## Getting Started

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/yourusername/gitlab-stack.git](https://github.com/yourusername/gitlab-stack.git)
   cd gitlab-stack
