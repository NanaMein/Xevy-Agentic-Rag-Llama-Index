


# Xevy — LlamaIndex RAG Experiment
[![wakatime](https://wakatime.com/badge/user/d64aba73-7380-4cf6-b03d-53ac2d212f60/project/c23a1e3d-fb4f-49a9-9983-5ac3356c5848.svg)](https://wakatime.com/badge/user/d64aba73-7380-4cf6-b03d-53ac2d212f60/project/c23a1e3d-fb4f-49a9-9983-5ac3356c5848)

An experimental repository under **Xevy** for testing and validating a Retrieval-Augmented Generation (RAG) setup using LlamaIndex, Microsoft Foundry models, ChromaDB, and Azure AI Search.

## Story / Background

I had been putting off the RAG implementation for **Mirai Aiko** for a while. I originally started building it with **Microsoft Agent Framework (MAF)**, which abstracted away a lot of the underlying mechanics. Instead of speeding things up, the abstraction left gaps that required constant workarounds, and progress stalled.

After stepping back to rethink the approach, I decided to switch to **LlamaIndex**—a framework I already understand well enough to read, navigate, and build with directly without relying on AI assistance to figure out what is happening under the hood. Before bringing this setup into Mirai Aiko, I spun up this Xevy experiment to test the pieces in isolation and make sure everything works cleanly.

## Purpose / Intention

- **Unblock RAG development:** Replace a frustrating, overly abstracted workflow with one that is transparent and easy to reason about.
- **Prototype safely:** Use Xevy as a low-pressure sandbox to test retrieval and model integration without cluttering or breaking Mirai Aiko.
- **Validate the upgrade path:** Start with a simple local vector store to verify the pipeline, then transition to cloud search before migrating the final setup into Mirai Aiko.

## Technology Stack

- **LlamaIndex:** Core framework handling data indexing, retrieval, and RAG orchestration.
- **Microsoft Foundry Models:** Foundation models used for generation and embeddings within the pipeline.
- **ChromaDB:** Lightweight local vector database used for initial prototyping and quick iteration.
- **Azure AI Search:** Target cloud search and vector store planned as the next step once the ChromaDB baseline is solid.

## Implementation / Experiments

This repository follows a straightforward progression from local prototyping to cloud-backed search:

1. **Local Prototyping with ChromaDB (Current):** Setting up the core LlamaIndex pipeline connected to Microsoft Foundry models using ChromaDB as a local vector store to verify retrieval behavior.
2. **Upgrading to Azure AI Search (Next):** Replacing ChromaDB with Azure AI Search to test how the LlamaIndex pipeline performs with a cloud-based search index.
3. **Transfer to Mirai Aiko (Goal):** Moving the working, tested implementation over to the Mirai Aiko project once the setup feels reliable.

## Running the Project

Setup instructions, dependencies, and execution steps are not yet specified while the initial ChromaDB prototype is still being put together.