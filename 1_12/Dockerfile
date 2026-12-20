FROM ubuntu:22.04
WORKDIR /app
COPY --from=node:16-bullseye-slim /usr/local/ /usr/local/
RUN apt-get update && apt-get install -y --no-install-recommends ca-certificates libstdc++6 && rm -rf /var/lib/apt/lists/*
COPY . .
RUN npm install && npm run build
RUN npm install -g serve@14.2.4
USER 10001:10001
EXPOSE 5001
CMD ["serve", "-s", "build", "-l", "5001"]
