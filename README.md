# Dapr Sidecar Playground

A comprehensive playground for exploring Dapr (Distributed Application Runtime) featuring two microservices with mTLS-enabled sidecars, demonstrating service-to-service communication through Dapr's service invocation building block.

## 🏗️ Architecture

This project demonstrates a microservices architecture with:

- **Service A**: Python Flask service running on port 8080 with Dapr sidecar on port 3500
- **Service B**: Python Flask service running on port 8081 with Dapr sidecar on port 3501
- **Dapr Sentry**: Certificate authority for mTLS (mutual TLS) authentication
- **Dapr Sidecars**: Runtime instances providing service discovery and communication

```
┌─────────────┐    ┌─────────────┐
│  Service A  │    │  Service B  │
│   :8080     │    │   :8081     │
└──────┬──────┘    └──────┬──────┘
       │                   │
       ▼                   ▼
┌─────────────┐    ┌─────────────┐
│  Dapr A     │    │  Dapr B     │
│   :3500     │    │   :3501     │
└─────────────┘    └─────────────┘
       │                   │
       └───────┬───────────┘
               ▼
      ┌─────────────┐
      │   Sentry    │
      │   :50001    │
      └─────────────┘
```

## 🚀 Features

- **mTLS Security**: Mutual TLS authentication between services
- **Service Discovery**: Automatic service resolution using mDNS
- **Service Invocation**: HTTP-based service-to-service communication
- **Health Checks**: Built-in health endpoints for monitoring
- **Docker Compose**: Easy local development and testing
- **Python Microservices**: Flask-based REST APIs

## 📋 Prerequisites

- Docker and Docker Compose
- Git
- Bash shell (for running test scripts)

## 🛠️ Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Yamparala-Venkata-Gopi/dapr-sidecar-playground.git
   cd dapr-sidecar-playground
   ```

2. **Start the services:**
   ```bash
   docker-compose up -d
   ```

3. **Wait for services to be ready:**
   ```bash
   docker-compose logs -f
   ```

## 🧪 Testing

### Manual Testing

Test individual service endpoints:

```bash
# Service A endpoints
curl http://localhost:8080/healthz
curl http://localhost:8080/api1
curl http://localhost:8080/api2

# Service B endpoints  
curl http://localhost:8081/healthz
curl http://localhost:8081/api1
curl http://localhost:8081/api2
```

### Dapr Service Invocation Testing

Use the provided test script to test service-to-service communication via Dapr:

```bash
chmod +x invoke_via_dapr.sh
./invoke_via_dapr.sh
```

This script demonstrates:
- Service A invoking Service B APIs through Dapr sidecar
- Service B invoking Service A APIs through Dapr sidecar
- Cross-service communication using Dapr's service invocation building block

### Service-to-Service Communication

Test the trigger endpoints that demonstrate cross-service calls:

```bash
# Service A triggers calls to Service B
curl http://localhost:8080/trigger-b

# Service B triggers calls to Service A  
curl http://localhost:8081/trigger-a
```

## 🔧 Configuration

### Dapr Configuration (`dapr/config.yaml`)
- **mTLS**: Enabled for secure communication
- **Tracing**: Disabled for performance
- **Name Resolution**: mDNS for local service discovery

### Sentry Configuration (`dapr/sentry-config.yaml`)
- **Trust Domain**: "public" for local development
- **Port**: 50001 for gRPC communication

### Docker Compose
- **Networks**: Isolated bridge network for services
- **Volumes**: Mounted configurations and credentials
- **Ports**: Exposed for external access and testing

## 📁 Project Structure

```
dapr-sidecar-playground/
├── docker-compose.yml          # Main orchestration file
├── invoke_via_dapr.sh         # Test script for Dapr communication
├── README.md                  # This file
├── service-a/                 # First microservice
│   ├── app.py                # Flask application
│   ├── Dockerfile            # Container definition
│   └── requirements.txt      # Python dependencies
├── service-b/                 # Second microservice
│   ├── app.py                # Flask application
│   ├── Dockerfile            # Container definition
│   └── requirements.txt      # Python dependencies
├── dapr/                     # Dapr configuration
│   ├── config.yaml           # Dapr runtime configuration
│   ├── sentry-config.yaml    # Sentry (CA) configuration
│   ├── components/           # Dapr components (if any)
│   └── credentials/          # mTLS certificates and keys
└── certs/                    # Additional certificates
```

## 🔍 Monitoring

### Service Health
- **Service A**: http://localhost:8080/healthz
- **Service B**: http://localhost:8081/healthz

### Dapr Sidecar Status
- **Dapr A**: http://localhost:3500/v1.0/healthz
- **Dapr B**: http://localhost:3501/v1.0/healthz

### Logs
```bash
# All services
docker-compose logs -f

# Specific service
docker-compose logs -f service-a
docker-compose logs -f daprd-a
```

## 🧹 Cleanup

Stop and remove all containers:

```bash
docker-compose down
```

Remove all containers, networks, and volumes:

```bash
docker-compose down -v --remove-orphans
```

## 🔐 Security Notes

- **mTLS**: Enabled by default for secure communication
- **Certificates**: Self-signed certificates for development
- **Trust Anchors**: Configured in Dapr sidecar environment
- **Production**: Replace with proper certificate authority for production use

## 📚 Dapr Concepts Demonstrated

- **Service Invocation**: HTTP-based service-to-service calls
- **Sidecar Pattern**: Dapr runtime alongside application services
- **Service Discovery**: Automatic service resolution
- **Security**: mTLS for authenticated communication
- **Configuration**: YAML-based Dapr runtime configuration

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Troubleshooting

### Common Issues

1. **Port conflicts**: Ensure ports 8080, 8081, 3500, 3501, and 50001 are available
2. **Certificate errors**: Check that the `dapr/credentials` directory contains valid certificates
3. **Service discovery**: Verify mDNS is working on your system
4. **Docker permissions**: Ensure Docker has proper permissions to create networks and volumes

### Debug Mode

Enable debug logging by setting environment variables:

```bash
export DAPR_LOG_LEVEL=debug
docker-compose up
```

### Reset Everything

Complete reset of the environment:

```bash
docker-compose down -v --remove-orphans
docker system prune -f
docker-compose up --build
```

## 🔗 Useful Links

- [Dapr Documentation](https://docs.dapr.io/)
- [Dapr Service Invocation](https://docs.dapr.io/developing-applications/building-blocks/service-invocation/)
- [Dapr mTLS](https://docs.dapr.io/operations/security/mtls/)
- [Docker Compose](https://docs.docker.com/compose/) 