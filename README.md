# Local Light LLM Agent

A lightweight, local agent that monitors a folder for text files, analyzes them using a local LLM (Large Language Model), archives them by category, and generates a daily briefing.

Designed for low-resource environments (2G-4G VRAM) using `llama.cpp` and quantized models (e.g., Qwen-1.8B).

## Features

- **Automated Monitoring**: Watches `./input_data` for new text files.
- **Local Inference**: Uses `llama-cpp-python` for privacy and offline capability.
- **Auto-Classification**: Categorizes files into Work, Personal, Finance, Junk, etc.
- **Archiving**: Moves processed files to `./archived/<Category>/`.
- **Daily Briefing**: Generates a Markdown report at 9:00 AM in `./reports/`.
- **Low Resource**: optimized for quantized GGUF models.

## Prerequisites

- Python 3.8+
- [Optional] GPU with CUDA support for faster inference (defaults to CPU if not available).

## Installation

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Download Model**:
   You need to download a GGUF model file. We recommend `Qwen1.5-1.8B-Chat-Q4_K_M.gguf`.

   **Option A: Using Hugging Face CLI (Recommended)**
   ```bash
   pip install huggingface_hub
   huggingface-cli download tensorblock/Qwen1.5-1.8B-Chat-GGUF Qwen1.5-1.8B-Chat-Q4_K_M.gguf --local-dir models --local-dir-use-symlinks False
   ```

   **Option B: Manual Download**
   Download [Qwen1.5-1.8B-Chat-Q4_K_M.gguf](https://huggingface.co/tensorblock/Qwen1.5-1.8B-Chat-GGUF/blob/main/Qwen1.5-1.8B-Chat-Q4_K_M.gguf) and place it in the `models/` folder.

   *Note: If the model is not found, the system will run in "Mock Mode" for testing purposes.*

## Usage

1. **Start the Agent**:
   ```bash
   python src/main.py
   ```

2. **Process Files**:
   Drop text files (chat logs, notes, etc.) into the `input_data/` folder. The agent will automatically pick them up, analyze them, and move them to `archived/`.

3. **View Reports**:
   A daily briefing will be generated in `reports/` at 9:00 AM.

## Configuration

You can modify `src/main.py` to change:
- `INPUT_DIR`: Folder to watch.
- `MODEL_PATH`: Path to your GGUF model.
- `REPORT_TIME`: Time to generate the daily report.
