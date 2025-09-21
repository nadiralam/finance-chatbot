# base image
FROM python:3.7

# WORK DIRECTORY
WORKDIR /app

# copy
COPY . /app

# run 
RUN pip install -r requirements.txt

# port 
EXPOSE 8501

# COMMAND
CMD ["python3", "app.py"]

