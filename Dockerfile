# Use official Python image
FROM python:3.11-slim

# Set working directory inside container
WORKDIR /app

# Copy requirements and install
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of your code
COPY src/ ./src/
COPY data/ ./data/

# Create logs folder
RUN mkdir -p logs

# Set environment variable placeholder (optional)
ENV CONN_STR="postgresql://neondb_owner:npg_UqCDb7LO8GJm@ep-fancy-mouse-a1ugksv6-pooler.ap-southeast-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require"

# Set default command to run ETL
CMD ["python", "-m", "src.run_etl"]