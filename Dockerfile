FROM tensorflow/tensorflow:2.17.0

WORKDIR /app

# Install dependencies
RUN pip install --no-cache-dir nltk numpy pandas
