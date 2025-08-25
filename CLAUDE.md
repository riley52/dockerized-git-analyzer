# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Course Context

This is a CS 544 (Big Data Systems) course repository containing:
- **Projects (p1-p8)**: 8 hands-on projects focusing on distributed systems, data processing, and containerization
- **Lectures (lec/)**: Code examples and Jupyter notebooks for various topics (Docker, gRPC, Spark, Cassandra, Kafka, etc.)  
- **Exams**: Past exam materials organized by semester

## Architecture Overview

### Project Structure
Each project (p1-p8) follows a consistent pattern:
- **README.md**: Project specifications, requirements, and submission guidelines
- **Docker containers**: Most projects use Docker for deployment and isolation
- **Multi-container architectures**: Projects often involve multiple containers communicating via gRPC, HTTP, or other protocols
- **Data processing**: Focus on handling large datasets with technologies like Spark, HDFS, Cassandra

### Key Technologies Used
- **Containerization**: Docker, docker-compose for multi-container deployments
- **Communication**: gRPC for inter-service communication, Protocol Buffers for serialization
- **Data Storage**: HDFS, Cassandra, MySQL, Parquet/CSV formats
- **Processing**: Apache Spark, Kafka for streaming, pandas/pyarrow for data manipulation
- **Web Services**: Flask for HTTP APIs, load balancing across replicas

## Development Commands

### Testing
- **Primary test tool**: `autobadger --project=pX` (where X is project number)
- **Verbose testing**: `autobadger --project=pX --verbose`
- **Test info**: `autobadger --info`
- The autobadger tool is used for local testing and matches the grading system

### Docker Operations
Common build patterns across projects:
```bash
# Single container projects
docker build . -t pX
docker run -d -m 512m pX

# Multi-container projects  
docker build . -f Dockerfile.service -t pX-service
docker compose up -d
```

### Environment Setup
```bash
# Virtual environment setup (when needed)
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# gRPC compilation (projects using Protocol Buffers)
python -m grpc_tools.protoc --python_out=. --grpc_python_out=. service.proto
```

## Common Development Patterns

### Docker Integration
- Most projects require Docker containers with specific memory limits (often 512MB)
- Multi-stage builds are common for gRPC projects requiring protocol buffer compilation
- Volume mounts used for data access: `-v ./inputs:/inputs`
- Container networking via docker-compose for service discovery

### Data Processing Architecture
- **Storage layer**: Typically uses HDFS, Cassandra, or file-based storage
- **Processing layer**: Spark jobs, streaming with Kafka
- **API layer**: HTTP/Flask or gRPC services for client interaction
- **Caching**: LRU caches implemented for performance optimization

### Concurrency & Threading
- gRPC servers often use ThreadPoolExecutor with specific max_workers settings
- Proper locking patterns required for thread-safe data structures
- File I/O should not hold locks (performance requirement)

### Service Communication
- gRPC for internal service-to-service communication
- Load balancing between replicas with retry logic
- Error handling for service failures and timeouts

## Project Submission Workflow

1. **Development**: Work locally, test with `autobadger`
2. **Docker deployment**: Ensure containers build and run correctly  
3. **Push to main**: Triggers automated grading via GitLab CI
4. **GitLab Issues**: Results appear as issues in the repository
5. **Late policy**: 3-day waiver available if 2 tests pass 3 days before deadline

## VM Access
- CSL VMs provided: `ssh NETID@cs544-NETID.cs.wisc.edu`  
- Requires UW Madison VPN connection
- VM reset available via https://proxmox.cs.wisc.edu

## Debugging
- `autobadger` source available for inspection and debugging
- Clone from GitLab for local modifications and breakpoint debugging
- Use `pip install ../autobadger/.` to apply local changes