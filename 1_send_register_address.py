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

"""Sends the registered address to a device with specified serial number and receives acknowledgement of address being registered."""

from constants import CONTROL_CODE, FUNCTION_CODE
from utilities import compute_bytes, send_and_receive

serial_number = "12345677654321" # Data 0-13 is serial number returned in response to previous query. The documentation states this is the serial number, but "12345677654321" was actually returned, which looks like a placeholder value

register_address = b'\x00' # Data 14 is register address as 0x00

data_to_send = b''.join([serial_number.encode(), register_address])

bytes_to_send = compute_bytes(control_code=CONTROL_CODE.REGISTER, function_code=FUNCTION_CODE.SEND_REGISTER_ADDRESS, data=data_to_send)

print("Sending: " + bytes_to_send.hex())

response = send_and_receive(bytes_to_send=bytes_to_send, length_of_data_to_receive=12)

print("Received: " + response.hex())

if (response[9].to_bytes() == b'\x06'):
    print("Successfully received expected ACK response")
else:
    print("Did not receive expected ACK response")

