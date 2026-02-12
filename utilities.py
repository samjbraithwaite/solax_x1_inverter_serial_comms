#!/usr/bin/env python3
# Copyright (C) 2026 Sam Braithwaite

# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.

# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.

# You should have received a copy of the GNU General Public License
# along with this program.  If not, see <https://www.gnu.org/licenses/>.

"""Utility functions common to all scripts."""

import socket
from constants import HOST, PORT, HEADER, SOURCE_ADDRESS, DESTINATION_ADDRESS, CONTROL_CODE, FUNCTION_CODE

def compute_bytes(control_code: CONTROL_CODE, function_code: FUNCTION_CODE, data: bytes = b'') -> bytes:
    """
    Computes and returns bytes to send for given values.

    :param control_code: Control code of message to send
    :type control_code: class: constants.CONTROL_CODE
    :param function_code: Function code of message to send
    :type function_code: class: constants.FUNCTION_CODE
    :param data: Data to include in message if message type contains data, defaults to empty bytes object
    :type data: bytes, optional
    :return: Complete message to send
    :rtype: bytes

    """
    bytes_without_checksum = b''.join([HEADER, SOURCE_ADDRESS, DESTINATION_ADDRESS, control_code.value, function_code.value, len(data).to_bytes(), data])
    sum_for_checksum = 0
    for byte in bytes_without_checksum:
        sum_for_checksum += byte
    checksum_0 = (sum_for_checksum // 256).to_bytes() # Checksum first byte should be whole part of (sum of the previous 8 bytes) / 256
    checksum_1 = (sum_for_checksum % 256).to_bytes() # Checksum second byte should be the remainder
    return b''.join([bytes_without_checksum, checksum_0, checksum_1])

def send_and_receive(bytes_to_send: bytes, length_of_data_to_receive: int) -> bytes:
    """
    Sends specfied message to specified port on specified host and receives response with specified length.

    :param bytes_to_send: Message to send
    :type bytes_to_send: bytes
    :param length_of_data_to_receive: Length of response to receive
    :type length_of_data_to_receive: int
    :return: Response received
    :rtype: bytes
    """
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((HOST, PORT))
        s.settimeout(5)
        s.sendall(bytes_to_send)
        s.settimeout(5)
        return s.recv(length_of_data_to_receive)

