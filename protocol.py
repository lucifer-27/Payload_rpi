"""
===============================================================================
File    : protocol.py
Author  : Ansh Raval
Brief   : CubeSat Payload CAN Protocol Definitions

Description
-----------
This module contains all protocol definitions shared between the Raspberry Pi
Payload Software and the STM32 On-Board Computer (OBC).

The values defined here MUST always match the corresponding definitions in
the STM32 firmware (can_ids.h).

===============================================================================
"""

from enum import IntEnum

# =============================================================================
# CAN Identifiers
# =============================================================================

class CANID(IntEnum):
    """
    Standard 11-bit CAN Identifiers
    """

    # -------------------------------------------------------------------------
    # OBC -> Payload Commands
    # -------------------------------------------------------------------------

    PAYLOAD_CAPTURE = 0x100
    PAYLOAD_REQUEST_STATUS = 0x101
    PAYLOAD_REQUEST_METADATA = 0x102
    PAYLOAD_DELETE_IMAGE = 0x103
    PAYLOAD_RESET = 0x104

    # -------------------------------------------------------------------------
    # Payload -> OBC Messages
    # -------------------------------------------------------------------------

    PAYLOAD_ACK = 0x110
    PAYLOAD_STATUS = 0x111
    PAYLOAD_METADATA_MS = 0x112
    PAYLOAD_METADATA_SWIR = 0x113
    PAYLOAD_METADATA_LWIR = 0x114
    PAYLOAD_ERROR = 0x115
    PAYLOAD_HEARTBEAT = 0x116


# =============================================================================
# Payload Status
# =============================================================================

class PayloadStatus(IntEnum):
    """
    Current payload operating status.
    """

    IDLE = 0
    CAPTURING = 1
    PROCESSING = 2
    SAVING = 3
    READY = 4
    ERROR = 5


# =============================================================================
# Payload Internal State Machine
# =============================================================================

class PayloadState(IntEnum):
    """
    Internal software states of the Raspberry Pi payload application.
    """

    INITIALIZATION = 0
    IDLE = 1
    WAITING_COMMAND = 2
    CAPTURING = 3
    PROCESSING = 4
    SAVING = 5
    SENDING_METADATA = 6
    ERROR = 7


# =============================================================================
# Payload Commands
# =============================================================================

class PayloadCommand(IntEnum):
    """
    Commands received from the STM32 OBC.
    """

    CAPTURE = 0
    REQUEST_STATUS = 1
    REQUEST_METADATA = 2
    DELETE_IMAGE = 3
    RESET = 4


# =============================================================================
# ACK Status
# =============================================================================

class AckStatus(IntEnum):
    """
    Payload acknowledgement values.
    """

    REJECTED = 0
    ACCEPTED = 1


# =============================================================================
# Camera Types
# =============================================================================

class CameraType(IntEnum):
    """
    Supported payload cameras.
    """

    MULTISPECTRAL = 0
    SWIR = 1
    LWIR = 2


# =============================================================================
# Compression Status
# =============================================================================

class CompressionStatus(IntEnum):
    """
    Image compression status.
    """

    NONE = 0
    JPEG = 1
    PNG = 2


# =============================================================================
# Metadata Packet Layout
# =============================================================================
#
# Byte 0 : Payload Status
# Byte 1 : Mission ID High Byte
# Byte 2 : Mission ID Low Byte
# Byte 3 : Image ID High Byte
# Byte 4 : Image ID Low Byte
# Byte 5 : Image Size High Byte
# Byte 6 : Image Size Low Byte
# Byte 7 : Compression Status
#
# =============================================================================

STATUS_BYTE = 0

MISSION_ID_HIGH = 1
MISSION_ID_LOW = 2

IMAGE_ID_HIGH = 3
IMAGE_ID_LOW = 4

IMAGE_SIZE_HIGH = 5
IMAGE_SIZE_LOW = 6

COMPRESSION_BYTE = 7


# =============================================================================
# General CAN Configuration
# =============================================================================

CAN_DLC = 8


# =============================================================================
# Heartbeat Configuration
# =============================================================================

HEARTBEAT_DLC = 8


# =============================================================================
# Protocol Version
# =============================================================================

PROTOCOL_VERSION_MAJOR = 1
PROTOCOL_VERSION_MINOR = 0


# =============================================================================
# Helper Functions
# =============================================================================

def high_byte(value: int) -> int:
    """
    Return the high byte of a 16-bit integer.
    """
    return (value >> 8) & 0xFF


def low_byte(value: int) -> int:
    """
    Return the low byte of a 16-bit integer.
    """
    return value & 0xFF


def combine_bytes(high: int, low: int) -> int:
    """
    Combine two bytes into a 16-bit integer.
    """
    return (high << 8) | low