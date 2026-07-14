FROM python:3.12-slim

WORKDIR /code

# Install dependencies first (so Docker can cache this layer if code changes but deps don't)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Now copy the application code
COPY ./app ./app

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
