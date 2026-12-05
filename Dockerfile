# 1. Start from an official, lightweight Python base image
FROM python:3.12-slim

# 2. Set the working directory inside the container
WORKDIR /app

# 3. Copy only requirements first to leverage Docker's layer cache
COPY requirements.txt .

# 4. Install dependencies without caching pip archives to keep the image small
RUN pip install --no-cache-dir -r requirements.txt

# 5. Copy the rest of your application code
COPY . .

# 6. Document that the container listens on port 5000
EXPOSE 5000

# 7. Command to start the app when the container launches
CMD ["python", "app.py"]
