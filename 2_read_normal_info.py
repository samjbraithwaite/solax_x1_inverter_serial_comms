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

"""Sends query to device requesting normal info and receives response containing normal info."""

from constants import CONTROL_CODE, FUNCTION_CODE
from utilities import compute_bytes, send_and_receive

bytes_to_send = compute_bytes(control_code=CONTROL_CODE.READ, function_code=FUNCTION_CODE.QUERY_NORMAL_INFO)

print("Sending: " + bytes_to_send.hex())

response = send_and_receive(bytes_to_send=bytes_to_send, length_of_data_to_receive=61)

print("Received: " + response.hex())

temperature = int.from_bytes(response[9:11]) # value in degrees Celsius
yield_today = int.from_bytes(response[11:13]) / 10 # to give value in kWh
pv1_voltage = int.from_bytes(response[13:15]) / 10 # to give value in Volts
pv2_voltage = int.from_bytes(response[15:17]) / 10 # to give value in Volts
pv1_current = int.from_bytes(response[17:19]) / 10 # to give value in Amps
pv2_current = int.from_bytes(response[19:21]) / 10 # to give value in Amps
current_output = int.from_bytes(response[21:23]) / 10 # to give value in Amps
grid_voltage = int.from_bytes(response[23:25]) / 10 # to give value in Volts
grid_frequency = int.from_bytes(response[25:27]) / 100 # to give value in Hertz
power_output = int.from_bytes(response[27:29]) / 10 # to give value in Watts
yield_total = int.from_bytes(response[31:35]) / 10 # to give value in kWh
runtime_total = int.from_bytes(response[35:39]) # value in hours
inverter_mode = int.from_bytes(response[39:41])

print("Temperature = " + str(temperature) + " degrees C")
print("Yield today = " + str(yield_today) + " kWh")
print("PV1 voltage = " + str(pv1_voltage) + " V")
print("PV2 voltage = " + str(pv2_voltage) + " V")
print("PV1 current = " + str(pv1_current) + " A")
print("PV2 current = " + str(pv2_current) + " A")
print("Current output = " + str(current_output) + " A")
print("Grid voltage = " + str(grid_voltage) + " V")
print("Grid frequency = " + str(grid_frequency) + " Hz")
print("Power output = " + str(power_output) + " W")
print("Yield total = " + str(yield_total) + " kWh")
print("Runtime total = " + str(runtime_total) + " hours")
print("Inverter mode = " + str(inverter_mode))

