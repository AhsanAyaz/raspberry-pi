# ☸️ Kubernetes Cluster Node

Turn your Raspberry Pi into a Kubernetes cluster node - learn container orchestration!

## Overview

Build a mini Kubernetes cluster with multiple Raspberry Pis. Learn the same technology used by companies like Google, Netflix, and Spotify.

## What is Kubernetes?

- Container orchestration platform
- Automated deployment, scaling, management
- Industry-standard for cloud applications
- Great learning tool for DevOps/Cloud careers

## Requirements

- 2+ Raspberry Pi 4 (4GB+ RAM recommended)
- Good SD cards (32GB+, Class 10)
- Network switch
- Ethernet cables (WiFi not recommended)
- Stable power supply for each Pi

## Cluster Setup

### Preparation

```bash
# On each Pi:
# 1. Flash Raspberry Pi OS Lite (64-bit)
# 2. Enable SSH
# 3. Set static IPs
# 4. Set hostnames:
#    - Master: k8s-master
#    - Nodes: k8s-node1, k8s-node2, etc.
```

### Install K3s (Lightweight Kubernetes)

**Master Node:**
```bash
curl -sfL https://get.k3s.io | sh -

# Get token
sudo cat /var/lib/rancher/k3s/server/node-token

# Get cluster config
sudo cat /etc/rancher/k3s/k3s.yaml
```

**Worker Nodes:**
```bash
curl -sfL https://get.k3s.io | K3S_URL=https://MASTER_IP:6443 \
  K3S_TOKEN=YOUR_TOKEN sh -
```

### Verify Cluster

```bash
# On master
sudo kubectl get nodes

# Should show:
# NAME          STATUS   ROLES                  AGE
# k8s-master    Ready    control-plane,master   5m
# k8s-node1     Ready    <none>                 2m
# k8s-node2     Ready    <none>                 2m
```

## Deploy First Application

### Nginx Web Server

```yaml
# nginx-deployment.yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: nginx
spec:
  replicas: 3
  selector:
    matchLabels:
      app: nginx
  template:
    metadata:
      labels:
        app: nginx
    spec:
      containers:
      - name: nginx
        image: nginx:alpine
        ports:
        - containerPort: 80
---
apiVersion: v1
kind: Service
metadata:
  name: nginx
spec:
  selector:
    app: nginx
  ports:
  - port: 80
    targetPort: 80
  type: LoadBalancer
```

Deploy:
```bash
kubectl apply -f nginx-deployment.yaml

# Check status
kubectl get pods
kubectl get svc
```

## Dashboard

Install Kubernetes Dashboard:

```bash
# Install dashboard
kubectl apply -f https://raw.githubusercontent.com/kubernetes/dashboard/v2.7.0/aio/deploy/recommended.yaml

# Create admin user
cat <<EOF | kubectl apply -f -
apiVersion: v1
kind: ServiceAccount
metadata:
  name: admin-user
  namespace: kubernetes-dashboard
---
apiVersion: rbac.authorization.k8s.io/v1
kind: ClusterRoleBinding
metadata:
  name: admin-user
roleRef:
  apiGroup: rbac.authorization.k8s.io
  kind: ClusterRole
  name: cluster-admin
subjects:
- kind: ServiceAccount
  name: admin-user
  namespace: kubernetes-dashboard
EOF

# Get token
kubectl -n kubernetes-dashboard create token admin-user

# Access dashboard
kubectl proxy
# Visit: http://localhost:8001/api/v1/namespaces/kubernetes-dashboard/services/https:kubernetes-dashboard:/proxy/
```

## Useful Commands

### Cluster Management
```bash
# View nodes
kubectl get nodes

# View all resources
kubectl get all --all-namespaces

# Describe node
kubectl describe node k8s-node1

# View cluster info
kubectl cluster-info
```

### Pods
```bash
# List pods
kubectl get pods

# Describe pod
kubectl describe pod POD_NAME

# View logs
kubectl logs POD_NAME

# Execute command in pod
kubectl exec -it POD_NAME -- /bin/sh
```

### Deployments
```bash
# List deployments
kubectl get deployments

# Scale deployment
kubectl scale deployment nginx --replicas=5

# Update deployment
kubectl set image deployment/nginx nginx=nginx:latest

# Rollback deployment
kubectl rollout undo deployment/nginx
```

### Services
```bash
# List services
kubectl get svc

# Describe service
kubectl describe svc nginx

# Delete service
kubectl delete svc nginx
```

## Example Applications

### WordPress + MySQL

```yaml
# mysql-deployment.yaml
apiVersion: v1
kind: Secret
metadata:
  name: mysql-secret
type: Opaque
data:
  password: cGFzc3dvcmQxMjM=  # base64 encoded
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: mysql
spec:
  selector:
    matchLabels:
      app: mysql
  template:
    metadata:
      labels:
        app: mysql
    spec:
      containers:
      - name: mysql
        image: mysql:5.7
        env:
        - name: MYSQL_ROOT_PASSWORD
          valueFrom:
            secretKeyRef:
              name: mysql-secret
              key: password
        - name: MYSQL_DATABASE
          value: wordpress
        ports:
        - containerPort: 3306
---
apiVersion: v1
kind: Service
metadata:
  name: mysql
spec:
  selector:
    app: mysql
  ports:
  - port: 3306
```

### Monitoring with Prometheus

```bash
# Install Helm
curl https://raw.githubusercontent.com/helm/helm/main/scripts/get-helm-3 | bash

# Add Prometheus repo
helm repo add prometheus-community https://prometheus-community.github.io/helm-charts
helm repo update

# Install Prometheus
helm install prometheus prometheus-community/kube-prometheus-stack
```

## Persistent Storage

### Local Storage

```yaml
apiVersion: v1
kind: PersistentVolume
metadata:
  name: local-pv
spec:
  capacity:
    storage: 10Gi
  accessModes:
  - ReadWriteOnce
  hostPath:
    path: /mnt/data
```

### NFS Storage

Better for multi-node access:

```bash
# Setup NFS server on one Pi
sudo apt install nfs-kernel-server
sudo mkdir /mnt/nfs
sudo chown nobody:nogroup /mnt/nfs
echo "/mnt/nfs *(rw,sync,no_subtree_check)" | sudo tee -a /etc/exports
sudo exportfs -a
```

## Load Balancing

### MetalLB

```bash
# Install MetalLB
kubectl apply -f https://raw.githubusercontent.com/metallb/metallb/v0.13.7/config/manifests/metallb-native.yaml

# Configure IP pool
cat <<EOF | kubectl apply -f -
apiVersion: metallb.io/v1beta1
kind: IPAddressPool
metadata:
  name: default-pool
  namespace: metallb-system
spec:
  addresses:
  - 192.168.1.240-192.168.1.250
EOF
```

## Ingress Controller

### Traefik

```bash
helm repo add traefik https://traefik.github.io/charts
helm install traefik traefik/traefik
```

## Resource Limits

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: limited-app
spec:
  template:
    spec:
      containers:
      - name: app
        image: nginx
        resources:
          requests:
            memory: "64Mi"
            cpu: "250m"
          limits:
            memory: "128Mi"
            cpu: "500m"
```

## Auto-Scaling

```yaml
apiVersion: autoscaling/v1
kind: HorizontalPodAutoscaler
metadata:
  name: nginx-hpa
spec:
  scaleTargetRef:
    apiVersion: apps/v1
    kind: Deployment
    name: nginx
  minReplicas: 2
  maxReplicas: 10
  targetCPUUtilizationPercentage: 50
```

## CI/CD Integration

### GitLab Runner

```bash
helm repo add gitlab https://charts.gitlab.io
helm install gitlab-runner gitlab/gitlab-runner
```

### ArgoCD

```bash
kubectl create namespace argocd
kubectl apply -n argocd -f https://raw.githubusercontent.com/argoproj/argo-cd/stable/manifests/install.yaml
```

## Cluster Maintenance

### Update K3s

```bash
# Master
curl -sfL https://get.k3s.io | sh -

# Workers (one at a time)
curl -sfL https://get.k3s.io | K3S_URL=https://MASTER_IP:6443 \
  K3S_TOKEN=YOUR_TOKEN sh -
```

### Backup

```bash
# Backup etcd (K3s handles this)
sudo k3s etcd-snapshot save

# List snapshots
sudo k3s etcd-snapshot ls

# Restore
sudo k3s server --cluster-reset --cluster-reset-restore-path=/var/lib/rancher/k3s/server/db/snapshots/SNAPSHOT
```

## Troubleshooting

### Node Not Ready

```bash
# Check node status
kubectl describe node NODE_NAME

# Check K3s service
sudo systemctl status k3s
# or
sudo systemctl status k3s-agent

# View logs
sudo journalctl -u k3s -f
```

### Pod Issues

```bash
# Describe pod
kubectl describe pod POD_NAME

# View logs
kubectl logs POD_NAME

# Check events
kubectl get events
```

### Network Issues

```bash
# Check DNS
kubectl run -it --rm debug --image=busybox --restart=Never -- nslookup kubernetes

# Check connectivity
kubectl run -it --rm debug --image=busybox --restart=Never -- wget -O- http://SERVICE_NAME
```

## Performance Tips

- Use SSD instead of SD card
- Adequate cooling
- Stable power supply
- Wired networking
- Adequate RAM (4GB minimum)
- Monitor resource usage

## Use Cases

### Learning
- Practice Kubernetes
- DevOps skills
- CI/CD pipelines
- Cloud-native development

### Home Lab
- Self-hosted applications
- Development environment
- Testing deployments
- Microservices architecture

### Production (Small Scale)
- Personal websites
- Home automation
- Internal tools
- Edge computing

## Cost

### 3-Node Cluster
- 3× Pi 4 (4GB): $150
- 3× SD cards: $30
- Network switch: $20
- Power supplies: $30
- **Total: ~$230**

Compare to:
- AWS EKS: $70/month = $840/year
- Managed services: $50-200/month

## Resources

- [K3s Documentation](https://docs.k3s.io/)
- [Kubernetes Documentation](https://kubernetes.io/docs/)
- [Awesome Kubernetes](https://github.com/ramitsurana/awesome-kubernetes)
- [r/kubernetes](https://reddit.com/r/kubernetes)
