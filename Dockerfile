# Use an official lightweight Python runtime
FROM python:3.10-slim

RUN apt update -y && apt install awscli -y

# Set the working directory inside the container
WORKDIR /app

COPY . /app

RUN pip install --no-cache-dir -r requirements.txt

# Expose Flask port
EXPOSE 8080

CMD [ "python","app.py" ]