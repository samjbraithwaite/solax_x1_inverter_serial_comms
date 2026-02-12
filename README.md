# Solax X1-1.1 MINI solar inverter RS-485 serial comms

This repository contains some example Python scripts to communicate with the original Solax Power X1-1.1 MINI solar inverter via its RS-485 serial interface, based on the custom serial protocol used for this inverter.

## Introduction

The original Solax X1-Mini inverters do not support Modbus-TCP via the WiFi dongle and require a custom protocol instead of Modbus-RTU to be used to communicate with them and read data out via their RS-485 connection. This custom protocol is detailed in the Solax document included in this repository.

Please note that any use of these scripts with your inverter is at your own risk. The Solax protocol document also includes details of how to change configuration settings in the inverter. This functionality is not included in these scripts, as there is no reason to do this in normal usage and attempting this could potentially prevent the inverter from working properly.

## Hardware setup

I used a Waveshare "RS485 to POE ETH (B)" to communicate with the Solax X1-Mini inverter: https://www.waveshare.com/wiki/RS485_TO_POE_ETH_(B)

The scripts in this repository could be used with a different RS-485 interface such as a USB to RS-485 adapter, but the send_and_receive() function in utilities.py would need to be modified to work with that hardware.

As per the X1-1.1 MINI manual, when a RJ-45 terminated cable is connected to the RS-485 connector on the inverter, the blue wire (pin 4) should be connected to the "A" terminal on the Waveshare device and the white-and-blue striped wire (pin 5) should be connected to the "B" terminal on the Waveshare device. The manual does not specify which pin on the inverter provides a ground connection, so I left this unconnected.

Once the Waveshare device is powered up, it has the default IP address of 192.168.1.200 and provides a web interface. I then set the following parameters in the Waveshare web interface, taken from the Solax documentation.

* Device IP: 192.168.1.200 (default - if changed then update in constants.py)
* Device Port: 4196 (default - if changed then update in constants.py)
* Work Mode: TCP Server
* Baud rate: 9600
* Data bits: 8
* Parity: None
* Stop bits: 1
* Flow control: None
* No-Data-Restart: Disable
* No Data Restart Time: 5
* Reconnect-Time: 12
* Protocol: None
* Instruction Time out: 0
* Enable Multi-host: No
* RS485 Conflict Time Gap: 100

## 0_query_inverter.py

The initial query checks whether any compatible inverters are connected to the RS-485 bus which have not yet been "registered", or assigned an address.

When running 0_query_inverter.py, I received the following response: aa5500ffff0010800e31323334353637373635343332310673

From the Solax documentation, this should be interpreted as follows.

* Header = 0xAA 0x55
* Source address = 0x00 0xFF
* Destination address = 0xFF 0x00
* Control code = 0x10
* Function code = 0x80
* Data length = 0x0e
* Data 0 = 0x31 ("1")
* Data 1 = 0x32 ("2")
* Data 2 = 0x33 ("3")
* Data 3 = 0x34 ("4")
* Data 4 = 0x35 ("5")
* Data 5 = 0x36 ("6")
* Data 6 = 0x37 ("7")
* Data 7 = 0x37 ("7")
* Data 8 = 0x36 ("6")
* Data 9 = 0x35 ("5")
* Data 10 = 0x34 ("4")
* Data 11 = 0x33 ("3")
* Data 12 = 0x32 ("2")
* Data 13 = 0x31 ("1")
* Checksum = 0x06 0x73

The serial number was therefore returned as "12345677654321", which appears to be a placeholder value instead of the real serial number. This number is required in the next step.

## 1_send_register_address.py

The next query then "registers" the inverter by assigning it a destination address, specifying the serial number returned from the inverter in response to the previous query.

When running 1_send_register_address.py, I received the following response: aa550000ff00108101060296

Again from the Solax documentation, this should be interpreted as follows.

* Header = 0xAA 0x55
* Source address = 0x00 0x00
* Destination address = 0xFF 0x00
* Control code = 0x10
* Function code = 0x81
* Data length = 0x01
* Data 0 = 0x06
* Checksum = 0x02 0x96

The value of data 0 as 0x06 corresponds to an "ACK" (acknowledge), which indicated the register address request was successful.

## 2_read_normal_info.py, 3_read_ID_info.py and 4_read_config.py

The query to read normal info can then be run, which should return the current data from the inverter. This can be run periodically to query real-time data, but note that the Solax protocol document specifies that it should not be run more frequently than every 0.5 seconds.

Additional information can be obtained by running 3_read_ID_info.py and 4_read_config.py, although this is probably not required for normal use.

I found that the inverter appears to "forget" its registration when it powers down overnight (due to no power from the solar panels), so 0_query_inverter.py and 1_send_register_address.py will need to be run again each day to re-register the inverter, following which the inverter should remember the registration for the rest of the daylight hours.

