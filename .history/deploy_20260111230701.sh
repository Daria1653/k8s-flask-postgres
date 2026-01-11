#!/bin/bash

eval $(minikube docker-env)

docker build -t flask-app:latest .

kubectl apply -f k8s/service.yaml
kubectl apply -f k8s/pod2.yaml

sleep 10

kubectl apply -f k8s/pod1.yaml

echo "Waiting for pods..."
kubectl wait --for=condition=Ready pod/postgres-pod --timeout=60s
kubectl wait --for=condition=Ready pod/flask-pod --timeout=60s

echo "Pods status:"
kubectl get pods

echo "Services:"
kubectl get svc

echo "API available at: $(minikube service flask-service --url)"
EOF

chmod +x deploy.sh
./deploy.sh