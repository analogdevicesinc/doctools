<!-- lastmod 2022-11-18 -->
<!-- image -->

Simplifying System Integration TM

## Using Synchronous Smart Cards with the 73S12xxF

© 2008 Teridian Semiconductor Corporation.  All rights reserved.

Teridian Semiconductor Corporation is a registered trademark of Teridian Semiconductor Corporation. Simplifying System Integration is a trademark of Teridian Semiconductor Corporation. All other trademarks are the property of their respective owners.

Teridian Semiconductor Corporation makes no warranty for the use of its products, other than expressly contained in the Company's warranty detailed in the Teridian Semiconductor Corporation standard Terms and Conditions.  The company assumes no responsibility for any errors which may appear in this document, reserves the right to change devices or specifications detailed herein at any time without notice and does not make any commitment to update the information contained herein.  Accordingly, the reader is cautioned to verify that this document is current by comparing it to the latest version on http://www.teridian.com or by checking with your sales representative.

Teridian Semiconductor Corp., 6440 Oak Canyon, Suite 100, Irvine, CA 92618 TEL (714) 508-8800, FAX (714) 508-8877, http://www.teridian.com

## Table of Contents

|  |  |  | .........................................................................................................................................5 Basics......................................................................................................6 |
| - | - | - | - |
|  |  | 2-Wire Cards.................................................................................................................................6 | .........................................................................................................................................5 Basics......................................................................................................6 |
|  |  | 2.1.1 Answer to Reset................................................................................................................6 | .........................................................................................................................................5 Basics......................................................................................................6 |
|  |  | 2.1.2 Command and Response Processing...............................................................................7 | .........................................................................................................................................5 Basics......................................................................................................6 |
| 2.2 |  | 3-Wire Cards.................................................................................................................................7 | .........................................................................................................................................5 Basics......................................................................................................6 |
|  |  | 2.2.1 Answer to Reset................................................................................................................7 | .........................................................................................................................................5 Basics......................................................................................................6 |
|  |  | 2.2.2 Command and Response Processing...............................................................................8 | .........................................................................................................................................5 Basics......................................................................................................6 |
| 2.3 |  | I 2 C Cards.......................................................................................................................................8 | .........................................................................................................................................5 Basics......................................................................................................6 |
|  |  | 2.3.1 I 2 C Write Operations..........................................................................................................9 | .........................................................................................................................................5 Basics......................................................................................................6 |
|  |  | 2.3.2 I 2 C Read Operations .........................................................................................................9 | .........................................................................................................................................5 Basics......................................................................................................6 |
|  | 3 Using Synchronous Smart Cards with the | 73S12xxF...................................................................10 |  |
| 3.1 |  | Special Precautions when Using Synchronous Smart Cards.....................................................10 |  |
|  |  | 3.1.1 Synchronous Mode Clock ...............................................................................................10 |  |
|  |  | 3.1.2 Proper Use of Interrupts in Synchronous Mode..............................................................10 |  |
|  | 3.2 | 73S12xxF Operation...................................................................................................................10 |  |
|  | 3.2 | 3.2.1 2-Wire Card Operation ....................................................................................................11 |  |
|  | 3.2 | 3.2.2 3-Wire Card Operation ....................................................................................................14 |  |
|  | 3.2 | 3.2.3 I 2 C Card Operation..........................................................................................................16 |  |
|  | 4 Related Documentation....................................................................................................................19 | 4 Related Documentation....................................................................................................................19 |  |
|  | 5 Contact Information..........................................................................................................................19 | 5 Contact Information..........................................................................................................................19 |  |
| Appendix A................................................................................................................................................20 | Appendix A................................................................................................................................................20 | Appendix A................................................................................................................................................20 |  |
| A.1 2-Wire |  | Card Activation and ATR Retrieval.................................................................................21 |  |
| A.2 | 2-Wire Send Command to Sync Card with Start and Stop Bits .................................................24 | 2-Wire Send Command to Sync Card with Start and Stop Bits .................................................24 |  |
| A.3 | 2-Wire Read Data from Sync Card.............................................................................................26 | 2-Wire Read Data from Sync Card.............................................................................................26 |  |
| A.4 | 3-Wire Send Command to Sync Card with Start and Stop Bits .................................................27 | 3-Wire Send Command to Sync Card with Start and Stop Bits .................................................27 |  |
| A.5 | 3-Wire Read Data from Sync Card.............................................................................................29 | 3-Wire Read Data from Sync Card.............................................................................................29 |  |
| A.6 | Activate 1 2 C Type of Smart Card ...............................................................................................30 | Activate 1 2 C Type of Smart Card ...............................................................................................30 |  |
| A.7 | Perform Page Write to 1 2 C Mode Sync Card.............................................................................32 | Perform Page Write to 1 2 C Mode Sync Card.............................................................................32 |  |
| A.8 | Read Data from 1 2 C Type Sync Card ........................................................................................34 | Read Data from 1 2 C Type Sync Card ........................................................................................34 |  |

## Figures

| Figure 1: ATR Sequence...............................................................................................................................6 |
| - |
| Figure 2: Command Packet Format..............................................................................................................7 |
| Figure 3: Read Command Operation............................................................................................................7 |
| Figure 4: Write and Security Command Operation.......................................................................................7 |
| Figure 5: Read Command Operations..........................................................................................................8 |
| Figure 6: Write and Security Command Operations.....................................................................................8 |
| Figure 7: I 2 C Data Structure..........................................................................................................................8 |
| Figure 8: Device Address..............................................................................................................................9 |
| Figure 9: I 2 C Write Operation........................................................................................................................9 |
| Figure 10: I 2 C Read Operation......................................................................................................................9 |
| Figure 11: ATR Scope Capture...................................................................................................................11 |
| Figure 12: Command Frame.......................................................................................................................11 |
| Figure 13: Start Bit Zoom............................................................................................................................12 |
| Figure 14: Stop Bit Zoom............................................................................................................................12 |
| Figure 15: Start Bit and WAITTO................................................................................................................13 |
| Figure 16: ATR Interrupt Timing .................................................................................................................13 |
| Figure 17: 3-Wire Command Frame ...........................................................................................................14 |
| Figure 18: WAITTO Interrupt Timing on the Command Byte......................................................................15 |
| Figure 19: Zoom in on the Start of the Command Frame...........................................................................15 |
| Figure 20: Zoom in on the End of the Command Frame ............................................................................15 |
| Figure 21: I 2 C Transaction Start with Start Bit, Device Address and Memory Address .............................16 |
| Figure 22: I 2 C Transaction End with Stop Bit..............................................................................................17 |
| Figure 23: I 2 C Data Read............................................................................................................................18 |
| Figure 24 : I 2 C Read Operation Termination ..............................................................................................18 |
| Figure 25: 2-Wire Card Activation and ATR Retrieval Flowchart................................................................23 |
| Figure 26: 2-Wire Send Command Flowchart.............................................................................................25 |
| Figure 27: 2-Wire Read Data Flowchart .....................................................................................................26 |
| Figure 28: 3-Wire Send Command Flowchart.............................................................................................28 |
| Figure 29: 3-Wire Read Data Flowchart .....................................................................................................29 |
| Figure 30: I 2 C Card Activation Flowchart....................................................................................................31 |
| Figure 31: I 2 C Write Data Flowchart ...........................................................................................................33 |
| Figure 32: I 2 C Read Data Flowchart ...........................................................................................................37 |

## 1 Introduction

This document describes how to use synchronous smart cards with the 73S12xxF family.  The smart card block of the 73S12xxF family contains specific logic for running synchronous smart cards.  There are three primary sync smart card types; 2-wire, 3-wire and I 2 C smart cards.  Each of these card types will be described and how to operate these cards with the 73S12xxF sync card logic is detailed.

This document is intended for the application developer that needs to support synchronous smart cards. Understanding of basic Smart Card operation is helpful and required.  In addition, familiarity with the Teridian 73S12xxF smart card block is assumed for Asynchronous smart card operation.  Refer to the 73S12xxF data sheets for a detailed description of the smart card logic and control registers.

## 2 Synchronous Smart Card Basics

Most smart cards are the asynchronous type that operates similar to a standard serial UART for data transfer. Async cards contain a microcontroller and a real time operating system (RTOS) to provide all the functionality of the smart card according to the ISO-7816 specification.

Sync cards are typically thought of as memory cards that do not require the microcontroller functionality of Async cards.  The sync card only needs to read and write from the card's memory and, for some cards, provide simple security functions.

The async smart card interface requires a clock line (CLK) signal.  This clock is not used to clock the data transfers, but is supplied as a common timebase for the serial transfer logic and the microcontroller clock source.  Sync cards, as implied, use the CLK signal to clock the data one bit at a time for data transfers.

The 2-wire and 3-wire sync cards require the use of the Reset (RST) signal on the smart card interface to control the reset function of the cards, and in the case of the 3-wire card, differentiate the card command from the card output.

This document describes the format of the three types of cards based on the following:

2-wire card - SLE4432/SLE4442 3-wire card - SLE4418/SLE4428 I 2 C card - AT24C1024

Refer to the card data sheets for complete information.

## 2.1 2-Wire Cards

## 2.1.1 Answer to Reset

2-wire synchronous smart cards use the VCC, ground, I/O and RST smart card interface signals.  A card session begins with a card reset followed by an Answer To Reset (ATR).  The ATR of a sync card is fixed at 32 bits (4 bytes).  The activation sequence is shown in Figure 1.

Figure 1: ATR Sequence

<!-- image -->

The session starts with turning on the power to the card (Vcc).  Once the Vcc is stable, the RST signal is asserted high and the CLK will output a single pulse.  After the falling edge of CLK, the RST signal should be de-asserted.  The CLK should then be allowed to run for 32 cycles to capture all 32 bits of the ATR. After the falling edge of the last clock pulse, the card will release the I/O line.

## 2.1.2 Command and Response Processing

After the ATR response has been processed, the card is now ready to accept a command.  Commands are three bytes in length and are formatted as shown in Figure 2.

Byte 1

Command Byte 2

Address

Figure 2: Command Packet Format

Each byte is transmitted with least significant bit first.  The command byte is sent first and specifies the type of command to be executed.  This consists of read, write and security commands.  The second byte specifies the 8-bit address for the command to operate upon.  Since the address is limited to 8-bits, the size of the memory is 256-bytes max.  The last byte corresponds to a single byte of data.  Write operations are limited to single bytes writes.  Read operations ignore the data field and are considered don't care.

Each command begins with a start bit.  The start bit is defined as a falling edge on I/O while the CLK is high.  The command is transferred on 24 clocks and then followed by a stop bit.  Every command expects data (in case of a read operation) or an indication that it is processing the command (in the case of a write or security operation).  Figure 2 shows the command read operation and Figure 3 shows the write and security command operations.  Since these types of cards were based on an old flash based technology, they required a long write time.  To prevent any commands from being executed while the previous one is being processed, the status can be monitored as shown in Figure 3 or a delay can be executed to allow for the processing to complete.

Figure 3: Read Command Operation

<!-- image -->

Figure 4: Write and Security Command Operation

<!-- image -->

The RST signal is not used for normal transactions, but can be used as a break signal by applying a positive pulse on RST for a minimum duration.

## 2.2 3-Wire Cards

## 2.2.1 Answer to Reset

The ATR sequence is identical to the 2-wire cards as outlined in Section 2.1.1.

Byte 3

Data

## 2.2.2 Command and Response Processing

3-wire cards do not use start and stop bits.  Instead they use the RST signal to frame the command transactions.  Like the 2-wire cards, the commands are formatted in the same manner as shown in Figure 2.  The command byte differs from the 2-wire cards in that it uses the two LSBs of the command byte as address MSBs.  As a result, the 3-wire cards have 10 bits of address so the size of the memory is 1K bytes.   The read operation is shown in Figure 5.  As noted before, the write security operations take some time to complete.  Like the 2-wire cards, the processing time can be monitored as shown in Figure 6 or a delay can be added to allow the processing to terminate before issuing the next command.  The write and security operations are shown in Figure 6.

Figure 5: Read Command Operations

<!-- image -->

Figure 6: Write and Security Command Operations

<!-- image -->

## 2.3 I 2 C Cards

I 2 C cards do not support an ATR response.  They operate similar to a 2-wire card where start and stop bits are used.  They do not use commands, but use a combination of the read/write bit and the start bit to configure the type of operation to be performed.  They do require the transmission of an I 2 C address and a read/write bit for each transaction.  In addition, an acknowledge (ACK) bit is required after transferring every byte.  For every byte transmitted by a sender an active low ACK bit must be sent by the receiver to insure proper reception.  Figure 7 shows the data structure of a data packet.

Figure 7: I 2 C Data Structure

<!-- image -->

The first byte of a packet must contain the device address byte.  The 6 MSB must hold the I 2 C device address and contain a value of '1 0 1 0 0 0'.  Bit 1 contains the MSB of the 17-bit address or a '0' if data is being read back on the following byte.  Bit 0 contains the read/write bit.  Figure 8 shows the device address.  The device address will always begin with a start bit and be followed by either a memory address or read data depending on the operation being performed.  All write operations will require that the memory address is specified in the second byte.  Read operations can be configured to use the last used address or use a command to write the address for the read and then read the actual data.  This application note only considers use of the read operations with the address specified.

Figure 8: Device Address

<!-- image -->

## 2.3.1 I 2 C Write Operations

Write operations are formatted with the device address as the first byte.  Bit 1 of the device address contains the MSB of the memory address.  This is bit A16 so the memory configuration of this card is 131Kb.  The second byte contains address bits A15 to A8 and the third byte contains the address bits A7 to A0.  The fourth byte will contain the data to write to the address specified in the command.  If a single byte is to be written, then a stop bit will follow the ACK bit.  If more than one byte is to be written to successive memory locations, then the data is written in successive bytes of the command until the last one is written and then a stop bit follows it.  Figure 9 shows an I 2 Cwrite transaction.  As with all memory type cards, write operations must allow some time for the write operation to complete.

Figure 9: I 2 C Write Operation

<!-- image -->

## 2.3.2 I 2 C Read Operations

Read operations are a bit more complex.  Read operations can start at the current address from a previous transaction or the address can be specified in the current command.  When the address is specified in the current transaction, a dummy write sequence is required and then a read sequence is executed.  A dummy write will look identical to the sequence specified in Figure 9 up to the ACK bit after the LSB of the address is transferred.  Figure 10 shows the I 2 C read operation resuming from the last two bits of the dummy write.  A single byte can be read followed by a negative ACK (NACK) and a stop bit.  If more than one byte is to be read, then all received bytes will respond with an ACK until the last byte which is then followed by a NACK.  This protocol allows the reader to determine when the last byte is to be received.

Figure 10: I 2 C Read Operation

<!-- image -->

## 3 Using Synchronous Smart Cards with the 73S12xxF

The smart card block within the 73S12xxF device contains specific support for synchronous smart cards. See the 'Synchronous Operation Mode' section of the specific 73S12xxF data sheet for a description of the differences between Asynchronous and Synchronous operation within the smart card block.  The purpose of this application note is to describe how the smart card block should be used to operate a synchronous smart card.

## 3.1 Special Precautions when Using Synchronous Smart Cards

## 3.1.1 Synchronous Mode Clock

The CLK output is sourced by the ETU clock.  The ETU clock is a free running clock that can't be started or stopped.  As a result, the CLK output is not initialized and must be set to a high or low level before any synchronous transaction can begin.  The level is determined by the card type being used.  The CLK output must be started and allowed to run for a full clock cycle and then stopped at the desired logic level manually.  This is not desirable during a card session, so it is recommended to perform this initialization before the card is activated.  This can be done before turning on VCC to the card.  The CLK output will always be at '0' when VCC is off, but the smart card logic remains active.  The procedure for initializing the CLK output is as follows: Note: this procedure is only necessary from a power on or device reset condition as the CLK will be stopped after any card transaction.

1. Turn on the CLK by writing '0' to the CLKOFF bit in the SCCtl register.
2. Wait a minimum of 1 ETU.  This is necessary to ensure that both CLK edges are seen by the logic and allowed to stop the output at the desired level.
3. Set CLKLVL to the desired logic level and write '1' to the CLKOFF bit to stop the CLK output at the desired level.
4. Turn on VCC to the desired voltage.

For all synchronous transactions, the data is shifted to/from the data FIFOs on the falling edge of CLK and the data is read or written on the rising edge.  The CLK logic must output a falling edge on CLK to properly configure the FIFOs for read or write operations.  If the first edge of the CLK output is rising (after being started), this edge is ignored and the next rising edge will sample the first bit of the data.  It should be noted that the RLEN counter is incremented on the falling edge of CLK.

## 3.1.2 Proper Use of Interrupts in Synchronous Mode

When operating with Asynchronous cards, the transmit buffer empty and receive register full are used to control the interrupt processing for data transfer.  When using synchronous cards, these interrupts should not be used.  Instead, the clock counter (RLEN) should be used to keep track of the number of clock pulses output on CLK.  The best way to perform data transactions is to send data on a byte by byte basis since the data FIFOs are byte wide.  Setting the RLEN register to 8 will accomplish this.  This way the interrupts are generated when the FIFO is emptied or filled.  The value that is written to RLEN will need to be something other than 8 due to CLK limitations described above.  These exceptions will be explained later in this document.

## 3.2 73S12xxF Operation

The following sections describe how the three different synchronous smart card types operate with the 73S12xxF.  Each section describes how the ATR is retrieved (when applicable), how to send commands to the card and read data from the card.  Refer to the flowcharts in Appendix A.

## 3.2.1 2-Wire Card Operation

## 3.2.1.1  ATR Retrieval

The description of the ATR sequence for 2-wire cards is described in Section 2.2.1.  A scope capture for the ATR is shown in Figure 11.  Note that the RST is high during the first clock pulse.  As mentioned before, since the first edge of the CLK is a rising one, the data on the I/O is undefined.  This is no problem as it is a don't care during reset.  The first falling edge will configure the RX FIFO to receive the first bit from the card and the next rising edge will sample the data.  The flowchart for retrieving the ATR is shown in Figure 25.  This flowchart includes the steps necessary for initializing the CLK output low, making sure the card is inserted (or activation is blocked by hardware), turning on the card supply (VCC), generation of the RST pulse, reading the four byte ATR value and stopping the CLK when done.

Figure 11: ATR Scope Capture

<!-- image -->

## 3.2.1.2  Sending Commands

2-wire card commands must follow the format as described in Section 2.1.2.  The sequence must begin with a start bit and end with a stop bit.  An entire command frame shown in Figure 12.  A zoom of the start bit located at the left cursor of Figure 12 is shown in Figure 13.  A zoom of the stop bit located at the right cursor of Figure 12 is shown in Figure 14.

Figure 12: Command Frame

<!-- image -->

Figure 13: Start Bit Zoom

<!-- image -->

Figure 14: Stop Bit Zoom

<!-- image -->

The last byte of the command must load the RLEN register with a value of 9 to insure the last bit is clocked properly.   This is necessary because the first edge on CLK (after it is started) is falling.  The next rising edge will clock in the first bit of data.  Since RLEN was loaded with 8, the interrupt will occur on the 8 th falling edge.  The WAITTO (CLK counter = RLEN) ISR will load the address byte to the TX FIFO, but it won't be placed on the I/O line until the next falling edge on CLK.  The last bit of the command byte is placed on the I/O line when the interrupt is generated and is clocked on the rising edge of CLK.  Figure 15 shows the start bit (left cursor) and the command byte of a command frame.  The right cursor shows when the WAITTO is generated.  The next rising edge on CLK is actually clocking the MSB of the command byte.  In order not to miss clocking the last bit of the data byte, the last byte of a command frame must have RLEN set to 9.

Figure 15: Start Bit and WAITTO

<!-- image -->

When reading the ATR response, setting RLEN to 9 on the last byte is not necessary, because RLEN is set to 1 to generate the card reset and then RLEN is loaded with 8 for the four bytes of the ATR.  This sequence inherently provides the extra clock for the card reset.  This is shown in Figure 16.  The left cursor shows where the WAITTO is generated for RLEN = 1 and the right cursor shows where the interrupt is generated for RLEN = 8.

Figure 16: ATR Interrupt Timing

<!-- image -->

Figure 26 shows the send command flowchart.

## 3.2.1.3  Reading Data from the Card

When data is to be read from the card, the data must be clocked in after the stop bit.  The first byte of the data being read must set the RLEN counter at 9.  Since the CLK was stopped high after the stop bit, the first falling edge on CLK will configure the RX FIFO.  The RLEN counter is now at 8 and the data byte is ready to be read into the RX FIFO.  The subsequent bytes can set the RLEN at 8 during the ISR.  After the last byte is received, the CLK should be stopped high to prepare for the next start bit at the beginning of the next command frame.  The read data flowchart is shown in Figure 27.

## 3.2.2 3-Wire Card Operation

## 3.2.2.1  ATR Retrieval

The ATR retrieval for 3-wire cards is exactly the same as for 2-wire cards.  See Section 3.2.1.1.

## 3.2.2.2  Sending Commands

3-wire card commands must follow the format as described in Section 2.2.2.  Instead of using the start and stop bits as 2-wire cards, the 3-wire cards surround the command frame with the RST output set high.  3-wire card command frames are tricky with the 73S12xxF smart card logic as they expect the CLK to be stopped low and then start CLK so the first edge output is a rising edge.  As explained previously, the transmit and receive FIFOs require a falling edge on CLK to be configured before a rising edge will clock the data properly.  To work around this, the CLK should be high before starting the command frame. In this way, the CLK will start with a falling edge so the FIFOs are ready.  A scope capture of the command frame is shown in Figure 17.

Figure 17: 3-Wire Command Frame

<!-- image -->

The proper timing of the 3-wire card has the CLK low when the RST is taken high.  Unfortunately, to ensure the first edge output on CLK is a falling one, the RST can't be taken high while CLK is high.  To work around this, the CLK must be started and be allowed to go low before taking RST high to start the command frame.  By setting RLEN at 1 before starting CLK, the first falling edge of CLK will generate an interrupt and the ISR can then set RST high.  The ISR should then set RLEN to 7 and continue.  The WAITTO interrupt timing is shown in Figure 18.  The Left cursor shown the interrupt when RLEN = 1 and the right cursor shows the interrupt when RLEN = 7.  Figure 19 shows a zoom in of the CLK falling edge and the RST being set soon after by the ISR.  When the WAITTO interrupt occurs, the command byte has been sent and the address byte should be written to the TX FIFO.  From this point on, the RLEN configuration is identical to the 2-wire cards, where the address byte is sent to the TX FIFO with RLEN set at 8 and the data byte (last byte of the command frame) is sent with RLEN set to 9.

Figure 18: WAITTO Interrupt Timing on the Command Byte

<!-- image -->

Figure 19: Zoom in on the Start of the Command Frame

<!-- image -->

After the command frame is complete, the CLK should be stopped low.  This is shown in Figure 20.  The flowchart for sending command frames is shown in Figure 28.

Figure 20: Zoom in on the End of the Command Frame

<!-- image -->

## 3.2.2.3  Reading Data from the Card

Reading data from a 3-wire card is a bit unusual.  The CLK is low when the reading process begins. When CLK starts, the first clock pulse is ignored.  Refer to Figure 5 to see this.  This follows the same logic as the smart card block and therefore doesn't require any special processing except reading the first byte must load RLEN with 9 and then 8 thereafter.  The flowchart for reading data from a card is shown in Figure 29.

## 3.2.3 I 2 C Card Operation

As mentioned above, the I 2 C cards operate similar to the 2-wire cards.  They require the use of start and stop bits to begin and end transactions.  They differ in that they do not use specific commands or return an ATR and require ACK and NAK bits as part of the protocol.  The 73S12xxF smart card logic has provisions for I 2 C operation and contains a control bit (I2CMODE in the STXCTL register) to configure the smart card logic for I 2 C cards.  By setting this control bit, the logic is configured to switch the I/O data from the FIFOs to the I/O bit in the SCCtl (or SCECtl for the external interface) register when RLEN is reached or is set to 0.  When the interrupt is generated, the firmware must control the ACK bit manually through I/O and IOD (I/O direction control) bits.

When sending data to the card every byte must be followed with a valid ACK from the card.  The card will set the ACK bit low after the last bit is sent.  This occurs on the 9 th falling edge of CLK.  As a result, RLEN should be set to 9 for all bytes read and written from/to a card.  Figure 21 shows a transaction start with device address and memory address.  The left cursor shows the start bit.  The right cursor shows the ACK bit returned from the card.  Notice that the bit preceding the ACK bit (R/W bit) is low so the next two bytes must be the memory address. When a WAITTO interrupt is generated, the firmware must set the IOD bit for input, write the next byte to the TX FIFO, set RLEN to 9 and set the IOD bit low so the ACK bit can be read.  The ACK bit should be sampled in the middle of the ACK bit so it should be sampled ½ ETU after the interrupt.  A proper ACK is low, so if the ACK bit is high, there is an error and the proper error recovery algorithm should be executed.  The CLK has not been stopped so the next falling edge of CLK will automatically switch the I/O path back to the FIFO since the value of RLEN is no longer at the max value or 0 (since it was reloaded).  The setting of the IOD bit is overridden in the hardware so no reconfiguration is required.  At the beginning of the frame, the IOD bit is set for output to properly configure the start bit.  The IOD bit is overridden by hardware when the CLK is running and the value of the RLEN counter is not at the limit or 0.  At the end of a card write operation, the CLK should be stopped high and the IOD bit should be set for output and I/O set low.  A minimum 1 ETU delay should be allowed for the CLK output to stop high and then the I/O should be taken high to create the stop bit.  Figure 22 shows a capture of the stop bit.  The left cursor shows the last ACK and the right cursor shows the stop bit.  The I 2 C write data flow chart is shown in Figure 31.

Figure 21: I 2 C Transaction Start with Start Bit, Device Address and Memory Address

<!-- image -->

Figure 22: I 2 C Transaction End with Stop Bit

<!-- image -->

When reading data from the card, the device address has to be written to the card with or without the memory address.  If the R/W bit is set high, then the next byte after the ACK (designated as ACKW) will be the first bit of the read data.  If the R/W bit is low, then the memory address will follow the device address.  At the end of this frame and after the ACK bit, the CLK and the I/O should be stopped high to prepare for the start bit that must precede any card read where the memory address is specified.  The device address must be sent again.  This time with the R/W bit set high (for read).  At this point, the data can be read from the card.

Before reading data from the card, the ACK bit output (that follows the read data byte that will be designated as ACKR) should be configured by setting the IOD for output and the I/O bit low.  Waiting for the WAITTO may be too late as the ISR has to be serviced and then the ACKR bit has to be set.  To ensure that the ACKR bit is output to the card immediately after the last data bit is read, the IOD and I/O bits should be configured before the WAITTO interrupt is generated.  Setting this during the ACKW bit preceding the reading of the first bit of the read data stream may be too early.  To insure all the ACKs are properly configured, the first read ACKR bit should be configured somewhere in between these times. This is easily accomplished by waiting at least 1 ETU after the WAITTO interrupt for the ACKW input that precedes the first data read.  By waiting for at least 1 ETU, the last ACKW bit is allowed to fully complete before configuring the IOD and IO bits.  When the WAITTO ISR is serviced, RLEN should be set for 9 which will automatically connect the I/O to the RX FIFO on the next falling edge of CLK.  Waiting at least 1 ETU insures that this edge is output before configuring the IOD and IO bits.  This method insures the ACK bits are not during its bit time and the first ACKR is clean.

Figure 10 shows the proper format for an I 2 C read operation.  It begins with a start bit followed by the device address with the R/W bit set low to indicate that the memory address is to be written.  Figure 23 shows an example of a read operation.  The left cursor shows the start bit followed by the device address and a memory address of 0.  After the memory address is written, another start bit is generated (note: no stop was generated at the end of the memory address).   The right cursor of Figure 23 shows this start bit.  The device address is sent again, this time with the R/W bit set high to indicate that the data can now be read from the card.  After the ACK bit is verified, the smart card block is configured to receive data and set RLEN to 9.  Up to this point the operation of the ACK bit is the same as for the write operations.

Figure 23: I 2 C Data Read

<!-- image -->

The read operations can read continuous consecutive memory locations as long as the ACK from the reader is low.  The IO and IOD bits need to be set low after this ACK bit completes (device address with R/W set high).  This configures the ACK bit to output a logic zero for the next byte read after the WAITTO interrupt is generated.   The ISR will read the byte and set the RLEN to 9 to read the next byte.  To signal the card that the reader wants to stop reading, the last ACK must be set high.  During the ISR, if the next byte is to be the last one read, the IOD bit must be set for output and the I/O bit must be set high to generate the NAK after the previous ACK bit time is complete.  After the next WAITTO interrupt, the ACK bit will output a logic one (NAK) to signal the card that the read operation is complete.  The CLK should be stopped high with the IOD and I/O bits set low after the NAK bit time completes to prepare the stop bit. The I/O bit should then be set high to output the stop bit.  The read operation is now complete.  Figure 24 shows an example of the end of a read operation.  The left cursor marks the next to last ACK bit and the right cursor shows the last NAK bit.  The stop bit is shown after the NAK bit.

Figure 24 : I 2 C Read Operation Termination

<!-- image -->

## 4 Related Documentation

The following 73S12xxF documents are available from Teridian Semiconductor Corporation:

71S1210F Data Sheet 71S1209F Data Sheet 71S1215F Data Sheet 71S1217F Data Sheet

## 5 Contact Information

For more information about Teridian Semiconductor products or to check the availability of the 73S12xxF, contact us at:

6440 Oak Canyon Road Suite 100 Irvine, CA 92618-5201

Telephone: (714) 508-8800

FAX: (714) 508-8878

Email: scr.support@teridian.com

For a complete list of worldwide sales offices, go to http://www.teridian.com.

## Appendix A

The following figures show the flowcharts for each type of synchronous card.

Bold typeface denotes a register name. Italic typeface denotes a register bit name.

Note:  Only changes to registers are indicated.  Other bits remain unchanged.

## A.1   2-Wire Card Activation and ATR Retrieval

<!-- image -->

<!-- image -->

Figure 25: 2-Wire Card Activation and ATR Retrieval Flowchart

<!-- image -->

## A.2   2-Wire Send Command to Sync Card with Start and Stop Bits

<!-- image -->

Figure 26: 2-Wire Send Command Flowchart

<!-- image -->

## A.3   2-Wire Read Data from Sync Card

Figure 27: 2-Wire Read Data Flowchart

<!-- image -->

## A.4   3-Wire Send Command to Sync Card with Start and Stop Bits

<!-- image -->

Figure 28: 3-Wire Send Command Flowchart

<!-- image -->

## A.5   3-Wire Read Data from Sync Card

Figure 29: 3-Wire Read Data Flowchart

<!-- image -->

## A.6   Activate 1 2 C Type of Smart Card

<!-- image -->

Figure 30: I 2 C Card Activation Flowchart

<!-- image -->

## A.7   Perform Page Write to 1 2 C Mode Sync Card

<!-- image -->

Figure 31: I 2 C Write Data Flowchart

<!-- image -->

## A.8   Read Data from 1 2 C Type Sync Card

<!-- image -->

<!-- image -->

<!-- image -->

Figure 32: I 2 C Read Data Flowchart

<!-- image -->

## Revision History

| Revision | Date | Description |
| - | - | - |
| 1.0 | 12/18/2008 | First publication. |