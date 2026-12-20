FROM ubuntu:24.04
WORKDIR /usr/src/app
RUN apt-get update && apt-get install -y curl ca-certificates --no-install-recommends && rm -rf /var/lib/apt/lists/*
COPY script.sh .
CMD ["sh", "./script.sh"]
