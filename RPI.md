# CubeSat Payload Software – Raspberry Pi

Python-based payload software for a CubeSat imaging system running on a Raspberry Pi. The payload communicates with the STM32 On-Board Computer (OBC) over Classical CAN, captures images from multiple cameras, compresses and stores them, and transmits metadata back to the OBC.

---

# Overview

The Raspberry Pi acts as the payload processor for the CubeSat. It receives commands from the OBC, controls the cameras, stores captured images, generates metadata, and periodically reports its health through heartbeat messages.

This software is designed with a modular architecture to simplify development, testing, and future expansion.

---

# Features

- Classical CAN Communication
- Three-Camera Support
- Image Capture
- Image Compression
- Metadata Generation
- Heartbeat Transmission
- Command Processing
- Image Storage
- Error Reporting
- Modular Software Architecture

---

# System Architecture

```
                  STM32 OBC
                      │
               Classical CAN
                      │
        ┌─────────────┴─────────────┐
        │      Raspberry Pi         │
        │     Payload Computer      │
        └─────────────┬─────────────┘
                      │
      ┌───────────────┼────────────────┐
      │               │                │
      ▼               ▼                ▼
 CAN Interface   Camera Manager   Storage Manager
      │               │                │
      ▼               ▼                ▼
 Command Parser  Image Capture   Metadata Storage
```

---

# Repository Structure

```
payload/

│
├── payload_main.py          # Main application
├── can_interface.py         # CAN communication
├── camera.py                # Camera management
├── storage.py               # Image storage
├── metadata.py              # Metadata generation
├── protocol.py              # CAN protocol definitions
├── config.py                # Configuration
├── utils.py                 # Helper functions
│
├── images/                  # Captured images
├── logs/                    # Runtime logs
└── metadata/                # Metadata files
```

---

# Software Workflow

```
Initialize System
        │
        ▼
Initialize Cameras
        │
        ▼
Initialize CAN Interface
        │
        ▼
Initialize Storage
        │
        ▼
Send Heartbeat
        │
        ▼
Wait for CAN Command
        │
        ▼
Capture Images
        │
        ▼
Compress Images
        │
        ▼
Store Images
        │
        ▼
Generate Metadata
        │
        ▼
Transmit Metadata
        │
        ▼
Return to Idle
```

---

# Supported Cameras

The payload supports three imaging sensors:

- Multispectral Camera
- SWIR Camera
- LWIR Camera

All three cameras are triggered simultaneously during an image acquisition mission.

---

# CAN Communication

The Raspberry Pi communicates with the STM32 OBC using Classical CAN.

## Incoming Commands

- Capture Image
- Request Status
- Request Metadata
- Delete Image
- Reset Payload

## Outgoing Messages

- Payload ACK
- Payload Status
- Payload Heartbeat
- Multispectral Metadata
- SWIR Metadata
- LWIR Metadata
- Error Message

---

# Metadata

Each captured image generates metadata containing:

- Mission ID
- Camera Type
- Image ID
- Image Size
- Compression Status
- Timestamp

---

# Image Storage

Captured images are stored locally on the Raspberry Pi.

Example directory:

```
images/

Mission_0001/
    multispectral.jpg
    swir.jpg
    lwir.jpg
```

Metadata is stored separately for future retrieval.

---

# Error Handling

The payload software detects and reports:

- Camera initialization failure
- Camera capture failure
- CAN communication failure
- Storage errors
- Metadata generation errors

Errors are reported to the OBC through CAN.

---

# Development Environment

## Hardware

- Raspberry Pi 4 Model B
- CAN HAT / MCP2515 CAN Controller
- Three Camera Modules

## Software

- Raspberry Pi OS
- Python 3
- python-can
- OpenCV
- Pillow
- NumPy

---

# Installation

Clone the repository:

```bash
git clone https://github.com/<username>/CubeSat-Payload-RaspberryPi.git
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the payload software:

```bash
python3 payload_main.py
```

---

# Current Development Status

## Completed

- Project Architecture
- Communication Protocol Design
- OBC Interface Definition

## In Progress

- CAN Interface
- Camera Control
- Metadata Generation

## Planned

- Image Compression
- Image Storage
- Full Hardware Integration
- End-to-End Testing

---

# Future Improvements

- Lossless and lossy compression modes
- Image integrity verification
- Telemetry logging
- Automatic fault recovery
- Configurable mission profiles
- Remote firmware updates

---

# License

This project is intended for educational and research purposes.

---

# Related Project

STM32 OBC Firmware:

**CubeSat-OBC-STM32**

The Raspberry Pi payload software communicates directly with the STM32 OBC firmware through a custom Classical CAN protocol.

---

# Version

Current Version:

```
v0.1.0
```

Initial development version.