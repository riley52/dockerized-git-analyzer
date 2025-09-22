# AI Usage in Part 2

### Q1. What prompt did you use to generate the initial Dockerfile? (1 point)

```
I prompted the model with a request to generate a Dockerfile that could install and run Ollama inside an Ubuntu base image. 
Specifically, I asked it to “create a Dockerfile for Ubuntu that installs Ollama so it can be run in a container.”
```

### Q2. What contents for the Dockerfile did in initially suggest? (2 points)

```
FROM ollama/ollama:latest

RUN apt-get update && apt-get install -y ca-certificates
RUN ollama pull gemma3:1b

EXPOSE 11434
CMD ["ollama", "serve"]
```

### Q3. Was there anything in the recommended file that was unusual, new to you, or not taught in class? (3 points)

* The suggestion to use prebuilt olama/ollama:latest base image was new to me as well as using CMD ["ollama", "serve"] as the containers default process was new.


### Q4. For the example you gave above, how did you verify what Gemini suggested is correct? (4 points)

For example, if you tried running some code to verify, describe that.  Or if you asked it for a citation, please link to what Gemini cited, and comment on whether the documentation supports Gemini's claims.

I tried to build the suggested Dockerfile and ran docker build and run and found the container exited right away since the model wasn't present yet.

### Q5. What is something that you had to fix or simplify about Gemini's original output? (4 points)

If you manually fixed something, say what.  If you fixed via followup prompts, please share at least one such prompt.

I couldn't run ollama pull gemma3:1b at the build time directly since there was no server running so I had to add extra steps to set it up first.


### Q6. After building the image, how did you verify the resulting Docker image works as intended? (6 points)

I rebuilt the image, then ran the container to check if it stayed alive and then checked the installed models inside the container. The finally ran the autograder to check all was going good.
