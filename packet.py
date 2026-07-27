"""
===============================================================================
File    : packet.py
Author  : Ansh Raval

Description
-----------
CAN packet classes for the CubeSat Payload Software.

Each class represents one CAN packet exchanged between the STM32 OBC
and the Raspberry Pi Payload.

===============================================================================
"""

from dataclasses import dataclass
import can

from protocol import *


# =============================================================================
# Base Packet
# =============================================================================

@dataclass
class BasePacket:
    """
    Base class for all CAN packets.
    """

    can_id: int

    def to_can_message(self):
        raise NotImplementedError

    @classmethod
    def from_can_message(cls, msg):
        raise NotImplementedError


# =============================================================================
# ACK Packet
# =============================================================================

@dataclass
class AckPacket(BasePacket):

    mission_id: int
    ack: AckStatus

    def __init__(self, mission_id, ack):
        self.can_id = CANID.PAYLOAD_ACK
        self.mission_id = mission_id
        self.ack = ack

    def to_can_message(self):

        data = bytearray(8)

        data[0] = PayloadStatus.IDLE

        data[1] = high_byte(self.mission_id)
        data[2] = low_byte(self.mission_id)

        data[3] = self.ack

        return can.Message(
            arbitration_id=self.can_id,
            data=data,
            is_extended_id=False
        )

    @classmethod
    def from_can_message(cls, msg):

        return cls(
            combine_bytes(msg.data[1], msg.data[2]),
            AckStatus(msg.data[3])
        )


# =============================================================================
# Status Packet
# =============================================================================

@dataclass
class StatusPacket(BasePacket):

    status: PayloadStatus
    mission_id: int

    def __init__(self, status, mission_id):

        self.can_id = CANID.PAYLOAD_STATUS
        self.status = status
        self.mission_id = mission_id

    def to_can_message(self):

        data = bytearray(8)

        data[0] = self.status

        data[1] = high_byte(self.mission_id)
        data[2] = low_byte(self.mission_id)

        return can.Message(
            arbitration_id=self.can_id,
            data=data,
            is_extended_id=False
        )

    @classmethod
    def from_can_message(cls, msg):

        return cls(
            PayloadStatus(msg.data[0]),
            combine_bytes(msg.data[1], msg.data[2])
        )


# =============================================================================
# Metadata Packet
# =============================================================================

@dataclass
class MetadataPacket(BasePacket):

    can_id: int

    mission_id: int
    image_id: int
    image_size: int
    compression: CompressionStatus

    def to_can_message(self):

        data = bytearray(8)

        data[0] = PayloadStatus.READY

        data[1] = high_byte(self.mission_id)
        data[2] = low_byte(self.mission_id)

        data[3] = high_byte(self.image_id)
        data[4] = low_byte(self.image_id)

        data[5] = high_byte(self.image_size)
        data[6] = low_byte(self.image_size)

        data[7] = self.compression

        return can.Message(
            arbitration_id=self.can_id,
            data=data,
            is_extended_id=False
        )

    @classmethod
    def from_can_message(cls, msg):

        return cls(
            msg.arbitration_id,
            combine_bytes(msg.data[1], msg.data[2]),
            combine_bytes(msg.data[3], msg.data[4]),
            combine_bytes(msg.data[5], msg.data[6]),
            CompressionStatus(msg.data[7])
        )


# =============================================================================
# Heartbeat Packet
# =============================================================================

@dataclass
class HeartbeatPacket(BasePacket):

    def __init__(self):

        self.can_id = CANID.PAYLOAD_HEARTBEAT

    def to_can_message(self):

        return can.Message(
            arbitration_id=self.can_id,
            data=bytearray(8),
            is_extended_id=False
        )

    @classmethod
    def from_can_message(cls, msg):

        return cls()


# =============================================================================
# Error Packet
# =============================================================================

@dataclass
class ErrorPacket(BasePacket):

    error_code: int

    def __init__(self, error_code):

        self.can_id = CANID.PAYLOAD_ERROR
        self.error_code = error_code

    def to_can_message(self):

        data = bytearray(8)

        data[0] = self.error_code

        return can.Message(
            arbitration_id=self.can_id,
            data=data,
            is_extended_id=False
        )

    @classmethod
    def from_can_message(cls, msg):

        return cls(msg.data[0])