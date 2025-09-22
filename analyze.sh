#!/bin/bash
export PATH=$PATH:/root/.ollama/bin
REPO_DIR="calculator"
if [ ! -d "$REPO_DIR" ]; then
    git clone https://git.doit.wisc.edu/cdis/cs/courses/cs544/misc/calculator.git "$REPO_DIR"
fi
cd "$REPO_DIR" || exit 1
git fetch origin
echo "Summarize the following code diff:" > ../prompt.txt
git diff origin/main..origin/fix >> ../prompt.txt
ollama serve &> ../ollama.log &
OLLAMA_PID=$!
sleep 10
cat ../prompt.txt | ollama run gemma3:1b
