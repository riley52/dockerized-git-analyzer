# P2 (3% of grade): gRPC and Containers

## Overview

In this project, you'll create a multi-container application for
looking up the addresses of houses in Madison with a given zipcode.
One set of containers will host the data and provide access via gRPC.
Their functionality is identical so that your application can continue
to operate even if one container fails.  Another set of containers
will provide an HTTP interface to the data.  This second set won't
actually store the original data, but will communicate with the first
set of containers to get the data necessary to answer queries.  The
second set of containers will have built-in LRU caches to reduce load
on the storage containers.

You will also learn and try to use [Aider](https://aider.chat/) for your
assignment. Aider is a useful tool that allows you to program with help of
LLM APIs.

Learning objectives:
* communicate via gRPC
* tolerate failures with replication and retries
* implement an LRU cache
* learn and use Aider

Before starting, please review the [general project directions](../projects.md).

## Aider
Starting from Project 2, we require you to use Aider, an AI tool that help you code.
The first part of this project is to set up Aider. It allows you to ask LLM models specific questions about the project, and Aider is able to directly modify your code. Since using it takes money, we will give you $50 of credits for it. Note that you will be using Aider for the rest of the assignments, use the credits wisely. To redeem the Google Cloud credits, for Lec001, please refer to this [link](https://canvas.wisc.edu/courses/478879/discussion_topics/2237793). For Lec002, please refer to this [link](https://canvas.wisc.edu/courses/478879/discussion_topics/2237941). Once you redeemed your credits, please follow this [link](https://git.doit.wisc.edu/YYANG682/aider_instr/-/blob/main/Introduction%20To%20Aider.md) to setup Aider.

To verify your Aider is set up correctly, run the following:
```bash
# replace /path/to/p2_NETID with path to your p2 repo for submission
cd /path/to/p2_NET_ID

# export the Gemini API key you obtained 
export GEMINI_API_KEY=...

# start Aider
# !!! Make sure you run Aider in your own github repo for submission.
aider --model gemini/gemini-2.5-flash --no-gitignore

# try to ask aider a question:
> /ask what is in my current working directory?

There are ... in your working directory.

# Then quit aider
Ctrl+d
```

As you ask questions to Aider, your prompts will be recorded in `./.aider.input.history`, and the prompts along with answers will be stored in `./.aider.chat.history.md` (you might need to run `ls -al` to see the files). Those two files will be stored in the working directory where you started `Aider`. For instance, if you run it in `~/`, then the files will be in `~/` directory.

For this project, you should run `Aider` in your own repository which is used for submission. In addition, you should also add your chat history with Aider to your repo. To do this, please follow the following steps:

```bash
cd /path/to/p2_NET_ID
git add .aider.chat.history.md .aider.input.history
git commit -m "Added Aider history"
git push
```

Whenever `Aider` helps you modify a file in the repo, it will create a commit automatically. For instance:

```bash
> Please help me remove WORK_DIR in Dockerfile. 

Dockerfile.cache
Add file to the chat? (Y)es/(N)o/(D)on't ask again [Yes]: Yes                                                              
I will remove the WORKDIR line from Dockerfile.cache.                                                                      
                      
Dockerfile.cache                                                                                                           
<<<<<<< SEARCH                                                                                                             
# Set the working directory in the container                                                                               
WORKDIR /app                                                                                                               
=======                                                                                                                    
>>>>>>> REPLACE                                                                                                            
Tokens: 2.8k sent, 47 received. Cost: $0.0011 message, $0.0011 session.
Applied edit to Dockerfile.cache
Commit 460c354 chore: Remove WORKDIR line from Dockerfile.cache  
You can use /undo to undo and discard each aider commit.
───────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
Dockerfile.cache 
```

The output below shows that `Aider` creates a commit for the change.
```bash
Commit 460c354 chore: Remove WORKDIR line from Dockerfile.cache  
```
Now, you just need to call `git push` then the changes will be reflected in GitLab.

Try to play with other commands in Aider, e.g. `/ask`, `/code`, `/add`, etc.. Below are a few examples:

```bash
> /code help me create a python file that prints hello world in current working directory                                  

I will create a new Python file named hello_world.py in your current working directory that prints "hello world".          

Here is the SEARCH/REPLACE block for the new file:                                                                         

                                                                                                                           
hello_world.py                                                                                                             
<<<<<<< SEARCH                                                                                                             
=======                                                                                                                    
print("hello world")                                                                                                       
>>>>>>> REPLACE                                                                                                            
                                                                                                                           
python3 hello_world.py                                                                                                     

Tokens: 2.7k sent, 70 received. Cost: $0.0011 message, $0.0011 session.

hello_world.py
Create new file? (Y)es/(N)o [Yes]: Yes                                                                                     
Applied edit to hello_world.py
Commit cd03230 feat: Create hello_world.py script                

python3 hello_world.py
Run shell command? (Y)es/(N)o/(D)on't ask again [Yes]: No                                                                  
───────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
hello_world.py 
```

```bash
> /add requirements-dev.txt                                                                                                

Added requirements-dev.txt to the chat
───────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
requirements-dev.txt                                                                                                       
> What does requirements-dev.txt I just added do?                                                                          

The requirements-dev.txt file specifies a Python package named autobadger to be installed as a development dependency. It  
instructs pip to fetch this package directly from a GitLab repository using a specific token for authentication and to use 
the master branch. This is typically used to install tools necessary for development, testing, or CI/CD, but not for the   
application's runtime.                                                                                                     


Tokens: 2.7k sent, 83 received. Cost: $0.0011 message, $0.0011 session.
───────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
requirements-dev.txt
```

## DOs and DONTs on using Aider
DOs:
- You can use Aider to explain the project to you.
- You can use Aider to generate code for you.
- You can use Aider to help you debug your code.

DONTs:
- **Don't paste the whole project description into Aider** - not only it costs more credits, but also will **get your grades deducted**. Instead, you should read the project description first, then put your own phrasing into the prompt.
- The AI model we are using is not 100% reliable - don't fully trust every line of code it writes, and you should be responsible for debugging.

**Once you finish each project, you are required to submit the chat history (`./.aider.input.history` and `./.aider.chat.history.md`). Plagiarism check will be applied to the prompts.**



## Introduction
You'll need to write code and Dockerfiles to start 5 containers like this:

<img src="arch.png" width=600>

Take a look at the provided Docker compose file (you may not modify
it).  Note that there are two services, "cache" with 3 replicas and
"dataset" with 2 replicas.  The cache replicas will forward random
ports on the VM (probably not 8000-8002) to port 8080 inside the
containers.

You should have Dockerfiles named "Dockerfile.cache" and "Dockerfile.dataset" that we can build like this to produce the Docker images for these two services:

```
docker build . -f Dockerfile.cache -t p2-cache
docker build . -f Dockerfile.dataset -t p2-dataset
```

Note that the compose file assumes there is a "PROJECT" environment
variable.  You can set it to p2 in your environment:

```
export PROJECT=p2
```

Whatever this is set to will be a prefix for the container names.  For
example, if it is "abc", your first cache container will be named
"abc-cache-1".  The autograder may use a prefix other than p2 and
will modify the build commands accordingly.

Web requests to the caching layer specify a zipcode, and the number of
addresses that should be returned (the "limit").  To find the answer,
cache containers will ask a dataset container via gRPC.  Requests will
alternate between the two dataset containers to balance the load.  If
one dataset server is down, temporarily or long run, the cache server
should attempt to use the other dataset server to obtain the result.

**Hint 1:** you should test your gRPC server before working on the HTTP/caching server.  Testing the gRPC server independently will probably involve writing some simple client programs beyond what we ask you to do.

**Hint 2:** think about whether there is any .sh script that will help you quickly test code changes.  For example, you may want it to rebuild your Dockerfiles, cleanup an old Compose cluster, and deploy a new cluster.

## Part 1: gRPC Server (Dataset Layer)

Define an RPC service called "PropertyLookup" in a .proto file.  It
should have a single RPC call named "LookupByZip".  This method should
accept a `zip` and `limit` (both int32 values) and return addresses in
a "repeated string" field.

A "dataset.py" server program should override `PropertyLookupServicer`
and start serving with the following code:

```python
server = grpc.server(futures.ThreadPoolExecutor(max_workers=1), options=[("grpc.so_reuseport", 0)])
# TODO: add servicer
server.add_insecure_port("0.0.0.0:5000")
server.start()
server.wait_for_termination()
```

The server should read Madison addresses from "addresses.csv.gz" (downloaded from https://data-cityofmadison.opendata.arcgis.com/datasets/a72d02a4fda34327ae68dd0c2fd07455_20/explore) prior to the first request so it is ready to return addresses.  Given a zipcode, it should return "limit" number of addresses (return the first ones according to an alphanumeric sort).

Create a Dockerfile.dataset that lets you build a Docker image with your code
and any necessary resources.  Note that we won't install any Python
packages (such as the gRPC tools) on our test VM, so it is important
that compiling your .proto file is one of the steps that happens
during Docker build.  Your Dockerfile should also directly copy in the
dataset at build time.

## Part 2: HTTP Server (Cache Layer)

Create an HTTP server in a "cache.py" file.  You can do this with the
help of the Flask framework: https://flask.palletsprojects.com/en/stable/.
Here is some starter code you can use:

```python
import flask
from flask import Flask

app = Flask("p2")

@app.route("/lookup/<zipcode>")
def lookup(zipcode):
    zipcode = int(zipcode)
    limit = flask.request.args.get("limit", default=4, type=int)
    return flask.jsonify({"addrs": ["TODO"], "source": "TODO", "error": None})

def main():
    app.run("0.0.0.0", port=8080, debug=False, threaded=False)

if __name__ == "__main__":
    main()
```

Extend the above code so that it makes gRPC calls to a dataset server
to get real addresses to return back.  Note that the Docker compose
file passes in a "PROJECT" environment variable that you can access
via `os.environ`.  When you deploy server.py in a Docker container
with the help of compose, the two dataset servers will be reachable at
"\<PROJECT\>-dataset-1:5000" and "\<PROJECT\>-dataset-2:5000", so you can
create the gRPC channels/stubs accordingly in cache.py.

Your cache.py program should alternate between sending requests to
dataset server 1 or 2 in order to balance load (the first request
should go to server 1).  In the "source" field of the returned JSON
value, return "1" or "2" to indicate to a client which dataset server
cache.py relied on to obtain the answer.

## Part 3: Retry

When a dataset server is down, your code in cache.py using the stub
will throw a `grpc.RpcError` exception.  When this happens, sleep
100ms, then try the other server.  If there are more failures, just
keep alternating, up to 5 times total.  At that point, specify an
informative string in the "error" field of the JSON being returned
(you can decide what it is, but one approach would be to convert the
exception to a string).

## Part 4: Caching

Imlement a cache in "cache.py" so that your caching server can
sometimes respond to HTTP requests without making a gRPC call to a
dataset server.

Specifications:
* implement an LRU cache of size 3
* a cache entry should consist of a zipcode and 8 corresponding addresses
* if an HTTP request specifies a limit <8 and there IS a corresponding cache entry, just slice the cache entry to get the desired number of addresses
* if an HTTP request specifies a limit <8 and there IS NOT a corresponding cache entry, request 8 addresses from the dataset server anyway so we can create a cache entry useful for subsequent requests
* if an HTTP request specifies a limit >8, we will not be able to use the cache to respond to the request, but you should still add the first 8 addresses to the cache (if not already present)
* caching should allow the HTTP servers to continue to function in a limited capacity even if all the dataset servers are down
* the "source" entry should be "cache" (no gRPC call necessary), or "1" or "2" (got the data from a dataset server)

## Submission

Read the directions [here](../projects.md) about how to create the
repo.

Please add `.aider.input.history`, and `./.aider.chat.history.md` to your repo, and fill in the `aider.md` file.

You have some flexibility about how you write your code, but we must be able to run it like this:

```
docker build . -f Dockerfile.cache -t p2-cache
docker build . -f Dockerfile.dataset -t p2-dataset
docker compose up -d
```

We will copy in the "docker-compose.yml" and "addresses.csv.gz" files,
overwriting anything you might have changed.

## Tester

Use the **autobadger** tool on your machine to run tests against your code:

```bash
autobadger --project=p2 --verbose
```

The `--verbose` flag will print more information to the console as your tests are running.

Pushing to `main` will submit your project and we will grade your code on `main` from a remote VM. A GitLab issue should be pushed to your repository shortly after you submit.
