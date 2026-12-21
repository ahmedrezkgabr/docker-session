# 1. Start from an image that already has Python
FROM python:3.12-slim

# 2. Work in /app inside the image
WORKDIR /app

# 3. Copy ONLY the dependency list first...
COPY requirements.txt .

# 4. ...and install. This layer is cached until requirements.txt changes.
RUN pip install --no-cache-dir -r requirements.txt

# 5. Now copy the code (this changes often, so it comes last)
COPY . .

# 6. Document which port the app listens on
EXPOSE 8000

# 7. The command the container runs when it starts
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
