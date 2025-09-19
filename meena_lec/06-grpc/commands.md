### Aider/Gemini Setup
- https://aistudio.google.com/
- create API key
    - `export GEMINI_API_KEY=<your-api-key-here>`
    - could be in .bashrc
- `pip3 install aider-install`
- `aider-install`
- `aider --model gemini/gemini-2.5-flash`

### Installation requirements
```python3
python3 -m venv venv
source venv/bin/activate
pip install grpcio-tools==1.74.0 grpcio==1.74.0 protobuf==6.32.1 aider-install
```

### To generate grpc code
```python3
python3 -m grpc_tools.protoc -I=. --python_out=. --grpc_python_out=. ????.proto
```

### Initial code

```python3
python3 # interactive mode

import math_pb2
math_pb2.MultReq(2, 3) # TypeError
math_pb2.MultReq(x=2, y=3)
pb = math_pb2.MultReq(x=2, y=3)
s = pb.SerializeToString()
type(s)
len(s)
pb = math_pb2.MultReq(x=2, y=654321)
s = pb.SerializeToString()
type(s)
len(s)
pb = math_pb2.MultReq(x=2, y=654321654321) # ValueError
# Why ValueError? Both Python and gRPC use variable length encoding for integers. Remember in Python we don't have any limits for integer size. But other programming languages (like Java) have limits. To facilitate communication between languges they enforced the caps.

rsp = math_pb2.MultReq.FromString(s)
print(rsp)
```
