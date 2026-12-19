# AI Educational Content Generator

A Streamlit application that uses Microsoft's Phi-3 Mini instruct model to draft structured educational material from an educator's course context. The repository also includes the original Jupyter notebook with text-generation and prompt-engineering experiments.

## Features

- Generate lesson material for a discipline and topic.
- Choose a learner level and academic goal.
- Specify the structure of the generated response.
- Cache the model between Streamlit reruns.
- Run locally with a compatible CPU or CUDA-enabled GPU.

## Project files

```text
.
├── app.py                 # Standalone Streamlit application
├── requirements.txt       # Python dependencies
├── SIT_GEN_AI_.ipynb      # Original experiments and prototype
└── README.md
```

## Requirements

- Python 3.10 or newer
- Internet access on the first run to download dependencies and the model from Hugging Face
- Sufficient memory for `microsoft/Phi-3-mini-4k-instruct`; a CUDA GPU is recommended. CPU inference can be slow and memory-intensive.

## Run locally

Create and activate a virtual environment, then install the dependencies:

```bash
python -m venv .venv
```

On Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

On macOS or Linux:

```bash
source .venv/bin/activate
```

Install and launch the app:

```bash
python -m pip install -r requirements.txt
streamlit run app.py
```

Streamlit prints a local URL, usually `http://localhost:8501`. The first launch downloads the model and may take several minutes.

### PyTorch installation

If the default `torch` package does not match your system, install the appropriate CPU or CUDA build by following the [official PyTorch installation selector](https://pytorch.org/get-started/locally/), then install the remaining dependencies from `requirements.txt`.

## Use the notebook

Open `SIT_GEN_AI_.ipynb` in Jupyter or Google Colab to explore the original text-generation examples. The notebook contains environment-specific setup cells; use `app.py` for a regular local run.

## Model and content note

The application uses [`microsoft/Phi-3-mini-4k-instruct`](https://huggingface.co/microsoft/Phi-3-mini-4k-instruct). Model files are downloaded by Transformers on first use. Generated output can be inaccurate or incomplete; educators should review it before classroom use.

## Author

Siva Ranjani
