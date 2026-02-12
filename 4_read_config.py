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

"""Sends query to device requesting current config and receives response containing current config."""

from constants import CONTROL_CODE, FUNCTION_CODE
from utilities import compute_bytes, send_and_receive

bytes_to_send = compute_bytes(control_code=CONTROL_CODE.READ, function_code=FUNCTION_CODE.QUERY_CONFIG)

print("Sending: " + bytes_to_send.hex())

response = send_and_receive(bytes_to_send=bytes_to_send, length_of_data_to_receive=79)

print("Received: " + response.hex())

wVpvStart = int.from_bytes(response[9:11]) / 10 # to give value in Volts
wTimeStart = int.from_bytes(response[11:13]) # value in seconds
wVacMinProtect = int.from_bytes(response[13:15]) / 10 # to give value in Volts
wVacMaxProtect = int.from_bytes(response[15:17]) / 10 # to give value in Volts
wFacMinProtect = int.from_bytes(response[17:19]) / 100 # to give value in Hertz
wFacMaxProtect = int.from_bytes(response[19:21]) / 100 # to give value in Hertz
wDciLimits = int.from_bytes(response[21:23]) / 1000 # to give value in Amps
wGrid10MinAvgProtectwDciLimits = int.from_bytes(response[23:25]) / 10 # to give value in Volts
wVacMinSlowProtect = int.from_bytes(response[25:27]) / 10 # to give value in Volts
wVacMaxSlowProtect = int.from_bytes(response[27:29]) / 10 # to give value in Volts
wFacMinSlowProtect = int.from_bytes(response[29:31]) / 100 # to give value in Hertz
wFacMaxSlowProtect = int.from_bytes(response[31:33]) / 100 # to give value in Hertz
wSafety = int.from_bytes(response[33:35])
wPowerfactor_mode = int.from_bytes(response[35:36])
wPowerfactor_data = int.from_bytes(response[36:37])
wUpperLimit = int.from_bytes(response[37:38])
wLowerLimit = int.from_bytes(response[38:39])
wPowerLow = int.from_bytes(response[39:40])
wPowerUp = int.from_bytes(response[40:41])
Qpower_set = int.from_bytes(response[41:43])
WFreqSetPoint = int.from_bytes(response[43:45]) / 100 # to give value in Hertz
WFreqDroopRate = int.from_bytes(response[45:47])
QuVupRate = int.from_bytes(response[47:49])
QuVlowRate = int.from_bytes(response[49:51])
WPowerLimitsPercent = int.from_bytes(response[51:53])
WWgra = int.from_bytes(response[53:55]) / 100 # to give value in percent
wWv2 = int.from_bytes(response[55:57]) / 10 # to give value in Volts
wWv3 = int.from_bytes(response[57:59]) / 10 # to give value in Volts
wWv4 = int.from_bytes(response[59:61]) / 10 # to give value in Volts
wQurangeV1 = int.from_bytes(response[61:63]) # value in percent
wQurangeV4 = int.from_bytes(response[63:65]) # value in percent
BVoltPowerLimtit = int.from_bytes(response[65:67])
WPowerManagerEnable = int.from_bytes(response[67:69])
WGlobalSeachMPPTStrartFlg = int.from_bytes(response[69:71])
WFrqProtectRestrictive = int.from_bytes(response[71:73])
WQuDelayTimer = int.from_bytes(response[73:75]) # value in seconds
WFreqActivePowerDelayTimer = int.from_bytes(response[75:77]) / 1000 # to give value in seconds

print("wVpvStart = " + str(wVpvStart) + " V")
print("wTimeStart = " + str(wTimeStart) + " seconds")
print("wVacMinProtect = " + str(wVacMinProtect) + " V")
print("wVacMaxProtect = " + str(wVacMaxProtect) + " V")
print("wFacMinProtect = " + str(wFacMinProtect) + " Hz")
print("wFacMaxProtect = " + str(wFacMaxProtect) + " Hz")
print("wDciLimits = " + str(wDciLimits) + " A")
print("wGrid10MinAvgProtectwDciLimits = " + str(wGrid10MinAvgProtectwDciLimits) + " V")
print("wVacMinSlowProtect = " + str(wVacMinSlowProtect) + " V")
print("wVacMaxSlowProtect = " + str(wVacMaxSlowProtect) + " V")
print("wFacMinSlowProtect = " + str(wFacMinSlowProtect) + " Hz")
print("wFacMaxSlowProtect = " + str(wFacMaxSlowProtect) + " Hz")
print("wSafety = " + str(wSafety))
print("wPowerfactor_mode = " + str(wPowerfactor_mode))
print("wPowerfactor_data = " + str(wPowerfactor_data))
print("wUpperLimit = " + str(wUpperLimit))
print("wLowerLimit = " + str(wLowerLimit))
print("wPowerLow = " + str(wPowerLow))
print("wPowerUp = " + str(wPowerUp))
print("Qpower_set = " + str(Qpower_set))
print("WFreqSetPoint = " + str(WFreqSetPoint) + " Hz")
print("WFreqDroopRate = " + str(WFreqDroopRate))
print("QuVupRate = " + str(QuVupRate))
print("QuVlowRate = " + str(QuVlowRate))
print("WPowerLimitsPercent = " + str(WPowerLimitsPercent))
print("WWgra = " + str(WWgra) + " %")
print("wWv2 = " + str(wWv2) + " V")
print("wWv3 = " + str(wWv3) + " V")
print("wWv4 = " + str(wWv4) + " V")
print("wQurangeV1 = " + str(wQurangeV1) + " %")
print("wQurangeV4 = " + str(wQurangeV4) + " %")
print("BVoltPowerLimtit = " + str(BVoltPowerLimtit))
print("WPowerManagerEnable = " + str(WPowerManagerEnable))
print("WGlobalSeachMPPTStrartFlg = " + str(WGlobalSeachMPPTStrartFlg))
print("WFrqProtectRestrictive = " + str(WFrqProtectRestrictive))
print("WQuDelayTimer = " + str(WQuDelayTimer) + " seconds")
print("WFreqActivePowerDelayTimer = " + str(WFreqActivePowerDelayTimer) + " seconds")

