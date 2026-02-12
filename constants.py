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

"""Global constants common to each individual script to send a specific message."""

from typing import Final
from enum import Enum

HOST: Final = "192.168.1.200"
"""IP address (or hostname) of WaveShare RS-485 gateway."""

PORT: Final = 4196
"""TCP port listening on WaveShare RS-485 gateway."""

HEADER: Final = b'\xAA\x55'
"""From Solax documentation."""

SOURCE_ADDRESS: Final = b'\xFF\x00'
"""From Solax documentation. Shouldn't matter as long as it is kept consistent."""

DESTINATION_ADDRESS: Final = b'\x00\x00'
"""Set in the Send Register Address message, but 0x00 0x00 works initially."""

class CONTROL_CODE(Enum):
    """Defines possible control codes for a message to send."""

    REGISTER = b'\x10'
    """Register message used with Initial Query function code and Send Register Address function code."""

    READ = b'\x11'
    """Read message used with Query Normal Info function code, Query ID Info function code and Query Config function code to read data from a device which has already been registered."""

class FUNCTION_CODE(Enum):
    """Defines possible function codes for a message to send."""

    INITIAL_QUERY = b'\x00'
    """Initial query used with Register control code before sending registered address to a device."""

    SEND_REGISTER_ADDRESS = b'\x01'
    """Send register address used with Register control code to set the registered address of a device."""

    QUERY_NORMAL_INFO = b'\x02'
    """Query used with Read control code to read normal info from a device."""

    QUERY_ID_INFO = b'\x03'
    """Query used with Read control code to read ID info from a device."""

    QUERY_CONFIG = b'\x04'
    """Query used with Read control code to read current config from a device."""

