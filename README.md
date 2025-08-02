# Cloud Native System Monitoring Application

A Flask-based system monitoring application deployed on AWS EKS with real-time CPU and memory usage visualization.

## Features

- Built with Flask and Python
- Real-time system (CPU and memory) monitoring using `psutil`
- Interactive gauge charts using Plotly
- Containerized with Docker
- Deployed on AWS EKS
- Container images stored in AWS ECR

## Screenshots

### Application Dashboard
![Application Dashboard](images/app.png)

### EKS Deployment
![EKS Deployment](images/aws_eks.png)

### ECR Repository
![ECR Repository](images/aws_ecr.png)

### Deployment connections in VS-code
![Deployment connections in VS-code](images/vscode_eks.png)

## Implementation Steps

### Prerequisites
- Python 3.9+
- Docker Desktop running
- AWS CLI configured with IAM user credentials
- kubectl installed and configured
- An existing EKS cluster

### Step 1: Local Development
```bash
# Clone the repository
git clone https://github.com/gauravramachandra/simple-CloudNative-SystemMonitoringApplication.git
cd simple-CloudNative-SystemMonitoringApplication

# Install dependencies
pip install -r requirements.txt

# Run the application locally
python app.py
# Access at http://localhost:5000
```

### Step 2: Create ECR Repository
```bash
# Create ECR repository
python ecr.py
# Note the repository URI from output
```

### Step 3: Docker Build and Push
```bash
# Build the Docker image
docker build -t my-flask-monitoring-app .

# Get ECR login token (replace with your region and account ID)
aws ecr get-login-password --region ap-south-1 | docker login --username AWS --password-stdin <your-account-id>.dkr.ecr.ap-south-1.amazonaws.com

# Tag image for ECR (use the URI from step 2)
docker tag my-flask-monitoring-app:latest <your-ecr-repository-uri>:latest

# Push image to ECR
docker push <your-ecr-repository-uri>:latest
```

### Step 4: Update EKS Deployment Script
```bash
# Edit eks.py to replace placeholders:
# - Update the image URI with your ECR repository URI
# - Verify container name and service configuration
```

### Step 5: Configure kubectl for EKS
```bash
# Update kubeconfig for your EKS cluster
aws eks update-kubeconfig --region ap-south-1 --name <your-cluster-name>

# Verify connection
kubectl get nodes
```

### Step 6: Deploy to EKS
```bash
# Deploy application to EKS
python eks.py

# Verify deployment
kubectl get deployments
kubectl get services
kubectl get pods
```

### Step 7: Access the Application
```bash
# Option 1: Port forward (for testing)
kubectl port-forward service/my-flask-service 5000:5000
# Access at http://localhost:5000

# Option 2: Expose via LoadBalancer (for production)
kubectl patch service my-flask-service -p '{"spec":{"type":"LoadBalancer"}}'
kubectl get services # Get external IP
```

## Troubleshooting

### If ECR push fails:
- Ensure Docker Desktop is running
- Check AWS credentials: `aws sts get-caller-identity`
- Verify ECR repository exists: `aws ecr describe-repositories`

### If EKS deployment fails:
- Check cluster exists: `aws eks describe-cluster --name <cluster-name>`
- Verify kubectl connection: `kubectl get nodes`
- Check IAM permissions for EKS operations

### If pods fail to start:
- Check logs: `kubectl logs <pod-name>`
- Verify image URI in deployment
- Check if image exists in ECR: `aws ecr list-images --repository-name my-cloud-native-monitoring-repo`
