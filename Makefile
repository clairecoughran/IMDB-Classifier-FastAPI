# Build the Docker image
build:
	docker build -t sentiment-api .

# Run the container
run:
	docker run -d --name sentiment-container -p 80:80 sentiment-api

# Stop the container
stop:
	docker stop sentiment-container

# Remove the container
clean:
	docker rm sentiment-container