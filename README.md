# FastAPI Backend Assessment

This repository contains a backend REST API developed using FastAPI and PostgreSQL as part of a backend engineering assessment. The objective of this project is to demonstrate clean backend architecture, asynchronous database connectivity, and RESTful API design using modern Python tools. The application is structured to be simple to run locally while following best practices such as environment-based configuration and secure handling of sensitive data.

The backend is built with FastAPI as the web framework, PostgreSQL as the relational database, SQLAlchemy (async) as the ORM, and asyncpg as the database driver. Uvicorn is used as the ASGI server, and Pydantic v2 is used for request and response validation. The application connects to a locally running PostgreSQL instance and performs database operations asynchronously for better performance and scalability.

The project follows a modular structure where the application entry point is defined in `main.py`, database configuration is handled in `database.py`, database models are defined using SQLAlchemy in `models.py`, and data validation schemas are defined using Pydantic in `schemas.py`. API routes are separated into router modules to keep the codebase clean and maintainable. This structure makes the application easy to extend and suitable for real-world backend development.

To run this project locally, PostgreSQL must be installed and running on the system. A database named `fastapi_db` should exist, and the database connection details are provided using environment variables. A virtual environment is used to manage dependencies and isolate the project environment. All required Python packages are listed in the `requirements.txt` file.

After cloning the repository, a virtual environment can be created and activated, dependencies installed, and environment variables configured using a `.env` file. The `.env` file contains sensitive information such as the database connection URL and is intentionally excluded from version control using a `.gitignore` file. A `.env.example` file is provided as a reference for setting up the required environment variables without exposing secrets.

Once the environment is set up, the application can be started using Uvicorn. When the server starts successfully, the application becomes available on `http://127.0.0.1:8000`. FastAPI automatically provides interactive API documentation using Swagger UI, which can be accessed at `http://127.0.0.1:8000/docs`. This interface can be used to test all available API endpoints without using external tools such as Postman.

The API exposes endpoints to verify application health and to interact with database-backed resources such as users and articles. On application startup, the database connection is initialized, and existing tables are detected using SQLAlchemy. The backend is designed to work without Docker and can be executed entirely in a local development environment, as required by the assessment.

Security best practices are followed by ensuring that sensitive configuration values are never committed to the repository. The `.gitignore` file explicitly excludes the `.env` file, virtual environment directories, cache files, and editor-specific configuration files. This ensures that the repository remains clean and safe to share publicly.

This project demonstrates core backend development skills including API design, asynchronous database integration, environment configuration, debugging, and clean project organization. It is intended to be easily reviewed, run locally, and extended if additional features or endpoints are required.

Author: Srinidhi Reddy  
Role: Backend / Python Developer
