#!/bin/bash

# Exit immediately if a command exits with a non-zero status.
set -e

# Directory where generated Python files will be placed
GEN_DIR="."

# Compile math.proto
python3 -m grpc_tools.protoc \
    --proto_path=. \
    --python_out=$GEN_DIR \
    --pyi_out=$GEN_DIR \
    --grpc_python_out=$GEN_DIR \
    math.proto

echo "math.proto compiled successfully."
