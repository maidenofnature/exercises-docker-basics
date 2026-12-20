FROM golang:1.24
WORKDIR /app
COPY go.mod go.sum ./
RUN go mod download
COPY . .
RUN go build -o server .
ENV PORT=8080
USER 10001
EXPOSE 8080
CMD ["./server"]
