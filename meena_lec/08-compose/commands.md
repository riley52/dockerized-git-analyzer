### Docker port forwarding 
```python3
pip3 freeze
pip3 freeze > requirements.txt
docker build . -t jupyter_demo
docker run -d -p localhost:7000:8000 jupyter_demo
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

### Docker compose demo
```python3
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# GRPC
python3 -u server.py > server_out &
python3 client.py 5440 # repeat multiple times

docker build -t . counter
docker run -d -p 127.0.0.1:4321:5440 counter
```

```
docker compose up
docker compose ps
docker compose down
```

