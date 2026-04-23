FROM sapmachine:21-jdk-ubuntu-22.04

# Install Python and ClamAV
RUN apt-get update && \
    apt-get install -y clamav clamav-daemon python3 python3-pip && \
    rm -rf /var/lib/apt/lists/*

# Setup ClamAV database directory
RUN mkdir -p /var/lib/clamav && \
    chown clamav:clamav /var/lib/clamav

# Install Python dependencies
RUN pip3 install requests

# Set working directory
WORKDIR /app

# Copy the scanner script
COPY scanner.py .

# Create directory for scanning (to be mounted)
RUN mkdir /plugins

# Initialize ClamAV database
RUN freshclam || true

# Run the scanner
CMD ["python3", "scanner.py"]
