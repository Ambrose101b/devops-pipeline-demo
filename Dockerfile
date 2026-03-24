# Use a lightweight official Python image
FROM python:3.9-slim

# The 'free' command requires the 'procps' package in Debian/Ubuntu Linux. 
# Let's install it inside our container!
RUN apt-get update && apt-get install -y procps

# Set the working directory inside the container
WORKDIR /app

# Copy our Python script from your computer into the container
COPY system_task.py .

# The command to run when the container starts
CMD ["python", "system_task.py"]
