# Xevy — LlamaIndex RAG Experiment

[![wakatime](https://wakatime.com/badge/user/d64aba73-7380-4cf6-b03d-53ac2d212f60/project/c23a1e3d-fb4f-49a9-9983-5ac3356c5848.svg)](https://wakatime.com/badge/user/d64aba73-7380-4cf6-b03d-53ac2d212f60/project/c23a1e3d-fb4f-49a9-9983-5ac3356c5848)

An experimental repository under **Xevy** for testing and validating a Retrieval-Augmented Generation (RAG) setup using LlamaIndex, Microsoft Foundry models, ChromaDB, and Azure AI Search, wrapped locally with FastAPI and Granian.

## Story / Background

I had been putting off the RAG implementation for **Mirai Aiko** for a while. I originally started building it with **Microsoft Agent Framework (MAF)**, which abstracted away a lot of the underlying mechanics. Instead of speeding things up, the abstraction left gaps that required constant workarounds, and progress stalled.

After stepping back to rethink the approach, I decided to switch to **LlamaIndex**—a framework I already understand well enough to read, navigate, and build with directly without relying on AI assistance to figure out what is happening under the hood. To make local testing easier to inspect and interact with, I also paired **FastAPI** with **Granian**—not for production deployment, but to get built-in API documentation and a cleaner web UI for managing the AI while experimenting. Before bringing any of this into Mirai Aiko, I spun up this Xevy experiment to test the pieces in isolation.

## Purpose / Intention

- **Unblock RAG development:** Replace a frustrating, overly abstracted workflow with one that is transparent and easy to reason about.
- **Improve local visibility and control:** Use FastAPI and Granian locally to get interactive API documentation and a better web UI for managing and testing the AI.
- **Prototype safely:** Use Xevy as a low-pressure sandbox to test retrieval, model integration, and local endpoints without cluttering or breaking Mirai Aiko.
- **Validate the upgrade path:** Start with a simple local vector store to verify the pipeline, then transition to cloud search before migrating the final setup into Mirai Aiko.

## Technology Stack

- **LlamaIndex:** Core framework handling data indexing, retrieval, and RAG orchestration.
- **Microsoft Foundry Models:** Foundation models used for generation and embeddings within the pipeline.
- **ChromaDB:** Lightweight local vector database used for initial prototyping and quick iteration.
- **Azure AI Search:** Target cloud search and vector store planned as the next step once the ChromaDB baseline is solid.
- **FastAPI:** Web framework used locally to expose endpoints, auto-generate API documentation, and support a web UI for managing the AI.
- **Granian:** HTTP/ASGI server paired with FastAPI to run and test the service locally.

## Implementation / Experiments

This repository follows a straightforward progression from local prototyping to cloud-backed search:

1. **Local RAG & Server Setup (Current):** Building the LlamaIndex pipeline connected to Microsoft Foundry models and ChromaDB, served locally via FastAPI and Granian for interactive API docs and a web UI to manage the AI.
2. **Upgrading to Azure AI Search (Next):** Replacing ChromaDB with Azure AI Search to test how the LlamaIndex pipeline performs with a cloud-based search index.
3. **Transfer to Mirai Aiko (Goal):** Moving the working, tested implementation over to the Mirai Aiko project once the setup feels reliable.

## Running the Project

Exact setup instructions, dependencies, and server commands are not yet specified while the local FastAPI, Granian, and ChromaDB prototype is still being wired up.


