# Chapter 7: Cloud Computing (Python Parallel Programming Cookbook, 2nd ed.)

Code examples for the five recipes in chapter 7.

| File | Recipe | What it is |
|---|---|---|
| `flask_app.py` | 3. PythonAnywhere | Starter Flask app for a PythonAnywhere web app |
| `dockerize.py` | 4. Docker | Flask app that gets containerized |
| `requirements.txt` | 4. Docker | Python dependencies (Flask) |
| `Dockerfile` | 4. Docker | Recipe that builds the image |
| `.dockerignore` | 4. Docker | Files Docker should leave out of the image |
| `lambda_function.py` | 5. Serverless | Hello World AWS Lambda handler |
| `test_dockerize.py` | 4. Docker | Test for the Flask app |
| `test_lambda_function.py` | 5. Serverless | Tests for the Lambda handler |

## Part A: Run the Flask app locally

Requires Python 3.9 or newer.

```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
python dockerize.py
```

Open http://localhost:5000. You should see `Hello World!`.

Turn on debug mode only on your own computer:

```bash
FLASK_DEBUG=1 python dockerize.py      # Windows PowerShell: $env:FLASK_DEBUG="1"
```

## Part B: Run the tests

```bash
pip install pytest
pytest test_dockerize.py test_lambda_function.py -v
```

## Part C: Docker (Recipe 4)

Install Docker Desktop (Windows or Mac) or Docker Engine (Linux) first.

Build the image. Note the `.` at the end, which means "use this folder":

```bash
docker build -t my-python-app .
```

Run the container, mapping computer port 5000 to container port 5000:

```bash
docker run -p 5000:5000 my-python-app
```

Open http://localhost:5000. Stop the container with `Ctrl+C`.

Useful commands:

```bash
docker images              # list images on your machine
docker ps                  # list running containers
docker ps -a               # include stopped containers
docker stop <container-id> # stop a running container
```

Note: the book's commands `docker build --tag dockerize.py` and `docker run ... dockerize.py` are wrong. The image name must come after `-t` in the build and after the port mapping in the run.

## Part D: PythonAnywhere (Recipe 3)

1. Create a free beginner account at pythonanywhere.com.
2. Open the **Web** tab, click **Add a new web app**, and choose **Flask** and a Python version.
3. Open the WSGI configuration file and point it to your app, or replace the starter file's contents with `flask_app.py`.
4. Click **Reload** and visit `yourname.pythonanywhere.com`.

## Part E: AWS Lambda (Recipe 5)

1. Sign in to the AWS console and open **Lambda**.
2. Choose **Create function**, select **Author from scratch**, and pick a current **Python 3** runtime. (The book's Python 2.7 is no longer offered.)
3. Under **Code**, replace the default code with the contents of `lambda_function.py`. Set the handler to `lambda_function.lambda_handler`.
4. Click **Deploy**, then **Test**. Create a test event with this body:

```json
{ "name": "Faryha" }
```

5. Check the **Execution result** and **Logs** (CloudWatch) sections.

Expected result body: `{"message": "Hello, Faryha, from Lambda!"}`

Remember that the free tier has limits, and you should delete the function when you finish.

## Versions

The book is from 2019 and uses Python 2.7 and 3.5, Flask 1.0.2, and `python:alpine3.7`. These files use Flask 3.0.3 and `python:3.12-slim`. Screenshots in the book may not match current consoles.
