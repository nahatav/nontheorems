# Everything needed to run the framework and reproduce the results: Python, nauty, a SAT solver and a C++ compiler.
#   docker build -f .devcontainer/Dockerfile -t nontheorems .
#   docker run --rm -it -v "$PWD":/work nontheorems python -m nontheorems verify --ci
FROM python:3.12-slim
RUN apt-get update && apt-get install -y --no-install-recommends nauty libnauty-dev g++ make git cadical \
    && rm -rf /var/lib/apt/lists/*
WORKDIR /work
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt python-sat scipy
COPY . .
RUN pip install --no-cache-dir -e .
CMD ["python", "-m", "nontheorems", "--help"]
