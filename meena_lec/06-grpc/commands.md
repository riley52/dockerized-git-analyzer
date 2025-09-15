### Aider/Gemini Setup
- https://aistudio.google.com/
- create API key
- export GEMINI_API_KEY="your-api-key-here"
- could be in .bashrc
- pip3 install aider-install
- aider-install
- aider --model gemini/gemini-2.5-flash

### Installation requirements
```python3
python3 -m venv venv
source venv/bin/activate
pip install grpcio-tools==1.74.0 grpcio==1.74.0 protobuf==6.32.1 aider-install
```
