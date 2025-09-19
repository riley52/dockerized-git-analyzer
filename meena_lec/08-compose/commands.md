### Docker port forwarding 
```python3
pip3 freeze
pip3 freeze > requirements.txt
docker build . -t jupyter_demo
docker run -d localhost:7000:8000 jupyter_demo
docker ps
curl localhost:7000
curl localhost:7001   
curl localhost:7000 -v
curl localhost:7000/lab
```

### SSH tunnel

``` python3
ssh -L localhost:8080:localhost:7000
```

### Docker compose
```python3
python3 -m venv venv
source venv/bin/activate
pip install grpcio-tools==1.74.0 grpcio==1.74.0 protobuf==6.32.1 aider-install
```

