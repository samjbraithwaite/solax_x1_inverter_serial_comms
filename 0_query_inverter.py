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

"""Sends initial query to device and receives response containing serial number."""

from constants import CONTROL_CODE, FUNCTION_CODE
from utilities import compute_bytes, send_and_receive

bytes_to_send = compute_bytes(control_code=CONTROL_CODE.REGISTER, function_code=FUNCTION_CODE.INITIAL_QUERY)

print("Sending: " + bytes_to_send.hex())

response = send_and_receive(bytes_to_send=bytes_to_send, length_of_data_to_receive=25)

print("Received: " + response .hex())

serial_number = ""
for byte in response[9:23]:
    serial_number += byte.to_bytes().decode()

print("Serial number = " + serial_number)

