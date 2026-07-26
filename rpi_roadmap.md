# Raspberry Pi Payload Software Development Roadmap

This document describes the planned implementation phases for the Raspberry Pi Payload Software used in the CubeSat Payload System.

Each phase builds upon the previous one to ensure the software remains modular, testable, and easy to debug.

---

# Overall Development Flow

```
Project Setup
      │
      ▼
CAN Communication
      │
      ▼
Camera Control
      │
      ▼
Image Processing
      │
      ▼
Metadata Generation
      │
      ▼
Storage Management
      │
      ▼
System Monitoring
      │
      ▼
Testing & Integration
```

---

# Phase 1 — Project Setup

## Objective

Create the project architecture and configuration.

### Tasks

- Create repository structure
- Create Python virtual environment
- Install required packages
- Configure CAN interface
- Configure logging
- Create configuration file

### Deliverables

- Repository initialized
- requirements.txt
- config.py
- Logging system

---

# Phase 2 — CAN Communication

## Objective

Implement communication with the STM32 OBC.

### Tasks

- Initialize CAN interface
- Receive CAN frames
- Decode payload commands
- Send ACK messages
- Send heartbeat
- Send status messages
- Handle communication errors

### Deliverables

- can_interface.py
- protocol.py

---

# Phase 3 — Camera Manager

## Objective

Control all payload cameras.

### Tasks

- Detect cameras
- Initialize cameras
- Capture images
- Handle camera failures
- Trigger simultaneous capture

### Deliverables

- camera.py

---

# Phase 4 — Image Processing

## Objective

Process captured images before storage.

### Tasks

- Generate image IDs
- Compress images
- Measure image size
- Verify successful capture

### Deliverables

- Image processing module

---

# Phase 5 — Storage Manager

## Objective

Store captured images and metadata.

### Tasks

- Create mission folders
- Save images
- Save metadata
- Delete images
- Manage storage capacity

### Deliverables

- storage.py

---

# Phase 6 — Metadata Manager

## Objective

Generate metadata required by the OBC.

### Metadata Fields

- Mission ID
- Camera Type
- Image ID
- Image Size
- Compression Status
- Timestamp

### Tasks

- Build metadata objects
- Convert metadata to CAN packets
- Respond to metadata requests

### Deliverables

- metadata.py

---

# Phase 7 — Payload Controller

## Objective

Implement the payload state machine.

### States

- Initialization
- Idle
- Capturing
- Processing
- Saving
- Ready
- Error

### Tasks

- Command processing
- Mission execution
- Error recovery

### Deliverables

- payload_main.py

---

# Phase 8 — Health Monitoring

## Objective

Continuously monitor payload health.

### Tasks

- Send heartbeat
- Monitor storage usage
- Monitor camera status
- Detect communication timeout
- System logging

### Deliverables

- Health monitoring module

---

# Phase 9 — Integration Testing

## Objective

Verify complete system operation.

### Test Cases

- CAN communication
- Capture command
- Image storage
- Metadata transmission
- Heartbeat
- Error handling
- Mission execution

### Deliverables

- Fully integrated payload software

---

# Project Structure

```
payload/

├── payload_main.py
├── can_interface.py
├── camera.py
├── storage.py
├── metadata.py
├── protocol.py
├── config.py
├── utils.py

images/
logs/
metadata/
```

---

# Current Progress

| Phase | Status |
|--------|--------|
| Project Setup | ✅ Complete |
| CAN Communication | ⬜ Not Started |
| Camera Manager | ⬜ Not Started |
| Image Processing | ⬜ Not Started |
| Storage Manager | ⬜ Not Started |
| Metadata Manager | ⬜ Not Started |
| Payload Controller | ⬜ Not Started |
| Health Monitoring | ⬜ Not Started |
| Integration Testing | ⬜ Not Started |

---

# Final Goal

Develop a reliable Raspberry Pi payload application capable of:

- Communicating with the STM32 OBC
- Capturing images from three cameras
- Compressing and storing images
- Generating metadata
- Responding to OBC commands
- Operating autonomously throughout the mission
