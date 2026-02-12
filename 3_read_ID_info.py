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

"""Sends query to device requesting ID info and receives response containing normal info."""

from constants import CONTROL_CODE, FUNCTION_CODE
from utilities import compute_bytes, send_and_receive

bytes_to_send = compute_bytes(control_code=CONTROL_CODE.READ, function_code=FUNCTION_CODE.QUERY_ID_INFO)

print("Sending: " + bytes_to_send.hex())

response = send_and_receive(bytes_to_send=bytes_to_send, length_of_data_to_receive=69)

print("Received: " + response.hex())

phases = int.from_bytes(response[9:10]) # 1 = single phase
rated_power = (response[10:16]).decode("utf-8") # should give 6 character string
firmware_version = (response[16:21]).decode("utf-8") # should give 5 character string
module_name = (response[21:35]).decode("utf-8") # should give 14 character string
factory_name = (response[35:49]).decode("utf-8") # should give 14 character string
serial_number = (response[49:63]).decode("utf-8") # should give 14 character string
rated_bus_voltage = (response[63:67]).decode("utf-8") # should give 4 character string

print("Phases: " + str(phases))
print("Rated power: " + rated_power)
print("Firmware version: " + firmware_version)
print("Module name: " + module_name)
print("Factory name: " + factory_name)
print("Serial number: " + serial_number)
print("Rated_bus_voltage: " + rated_bus_voltage)

