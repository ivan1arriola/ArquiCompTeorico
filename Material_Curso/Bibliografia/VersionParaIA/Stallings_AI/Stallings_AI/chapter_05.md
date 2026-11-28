# Internal Memory Technology

Source: William Stallings, Computer Organization and Architecture, 8th edition (2010).


## PDF page 181

```text
                                           CHAPTER

INTERNAL MEMORY
      5.1   Semiconductor Main Memory
                 Organization
                 DRAM and SRAM
                 Types of ROM
                 Chip Logic
                 Chip Packaging
                 Module Organization
                 Interleaved Memory
      5.2   Error Correction
      5.3   Advanced DRAM Organization
                 Synchronous DRAM
                 Rambus DRAM
                 DDR SDRAM
                 Cache DRAM
      5.4   Recommended Reading and Web Sites
      5.5   Key Terms, Review Questions, and Problems




158
```


## PDF page 182

```text
                                  KEY POINTS
    ◆ The two basic forms of semiconductor random access memory are dynamic
      RAM (DRAM) and static RAM (SRAM). SRAM is faster, more expen-
      sive, and less dense than DRAM, and is used for cache memory. DRAM is
      used for main memory.
    ◆ Error correction techniques are commonly used in memory systems. These
      involve adding redundant bits that are a function of the data bits to form an
      error-correcting code. If a bit error occurs, the code will detect and, usually,
      correct the error.
    ◆ To compensate for the relatively slow speed of DRAM, a number of ad-
      vanced DRAM organizations have been introduced. The two most com-
      mon are synchronous DRAM and RamBus DRAM. Both of these involve
      using the system clock to provide for the transfer of blocks of data.



   We begin this chapter with a survey of semiconductor main memory subsystems, in-
   cluding ROM, DRAM, and SRAM memories. Then we look at error control tech-
   niques used to enhance memory reliability. Following this, we look at more advanced
   DRAM architectures.


5.1 SEMICONDUCTOR MAIN MEMORY

   In earlier computers, the most common form of random-access storage for com-
   puter main memory employed an array of doughnut-shaped ferromagnetic loops
   referred to as cores. Hence, main memory was often referred to as core, a term that
   persists to this day. The advent of, and advantages of, microelectronics has long
   since vanquished the magnetic core memory. Today, the use of semiconductor chips
   for main memory is almost universal. Key aspects of this technology are explored
   in this section.

   Organization
   The basic element of a semiconductor memory is the memory cell. Although a vari-
   ety of electronic technologies are used, all semiconductor memory cells share cer-
   tain properties:
      • They exhibit two stable (or semistable) states, which can be used to represent
        binary 1 and 0.
      • They are capable of being written into (at least once), to set the state.
      • They are capable of being read to sense the state.
        Figure 5.1 depicts the operation of a memory cell. Most commonly, the cell
   has three functional terminals capable of carrying an electrical signal. The select
```


## PDF page 183

```text
                                Control                                   Control




                       Select                 Data in       Select                     Sense
                                  Cell                                      Cell


                                (a) Write                                 (b) Read
                    Figure 5.1 Memory Cell Operation



       terminal, as the name suggests, selects a memory cell for a read or write operation.
       The control terminal indicates read or write. For writing, the other terminal pro-
       vides an electrical signal that sets the state of the cell to 1 or 0. For reading, that ter-
       minal is used for output of the cell’s state. The details of the internal organization,
       functioning, and timing of the memory cell depend on the specific integrated circuit
       technology used and are beyond the scope of this book, except for a brief summary.
       For our purposes, we will take it as given that individual cells can be selected for
       reading and writing operations.

       DRAM and SRAM
       All of the memory types that we will explore in this chapter are random access.That is,
       individual words of memory are directly accessed through wired-in addressing logic.
             Table 5.1 lists the major types of semiconductor memory. The most common is
       referred to as random-access memory (RAM). This is, of course, a misuse of the
       term, because all of the types listed in the table are random access. One distinguish-
       ing characteristic of RAM is that it is possible both to read data from the memory
       and to write new data into the memory easily and rapidly. Both the reading and
       writing are accomplished through the use of electrical signals.


       Table 5.1 Semiconductor Memory Types

                                                                                 Write
        Memory Type                          Category       Erasure            Mechanism       Volatility
        Random-access memory                Read-write    Electrically,
                                                                              Electrically     Volatile
        (RAM)                               memory        byte-level
        Read-only memory (ROM)              Read-only                         Masks
                                                          Not possible
        Programmable ROM (PROM)             memory
                                                          UV light,
        Erasable PROM (EPROM)
                                                          chip-level                           Nonvolatile
        Electrically Erasable PROM          Read-mostly   Electrically,       Electrically
        (EEPROM)                            memory        byte-level
                                                          Electrically,
        Flash memory
                                                          block-level
```


## PDF page 184

```text
                 The other distinguishing characteristic of RAM is that it is volatile. A RAM
           must be provided with a constant power supply. If the power is interrupted, then the
           data are lost. Thus, RAM can be used only as temporary storage. The two traditional
           forms of RAM used in computers are DRAM and SRAM.
           DYNAMIC RAM RAM technology is divided into two technologies: dynamic and
           static. A dynamic RAM (DRAM) is made with cells that store data as charge on
           capacitors. The presence or absence of charge in a capacitor is interpreted as a bi-
           nary 1 or 0. Because capacitors have a natural tendency to discharge, dynamic
           RAMs require periodic charge refreshing to maintain data storage. The term
           dynamic refers to this tendency of the stored charge to leak away, even with power
           continuously applied.
                  Figure 5.2a is a typical DRAM structure for an individual cell that stores 1 bit.
           The address line is activated when the bit value from this cell is to be read or writ-
           ten. The transistor acts as a switch that is closed (allowing current to flow) if a volt-
           age is applied to the address line and open (no current flows) if no voltage is present
           on the address line.
                  For the write operation, a voltage signal is applied to the bit line; a high voltage
           represents 1, and a low voltage represents 0. A signal is then applied to the address
           line, allowing a charge to be transferred to the capacitor.
                  For the read operation, when the address line is selected, the transistor turns
           on and the charge stored on the capacitor is fed out onto a bit line and to a sense
           amplifier. The sense amplifier compares the capacitor voltage to a reference value
           and determines if the cell contains a logic 1 or a logic 0. The readout from the cell
           discharges the capacitor, which must be restored to complete the operation.

                                                                         dc voltage



               Address line
                                                             T3                           T4



                                                       T5   C1                                C2   T6
                Transistor


                          Storage
                         capacitor
                                                             T1                           T2


Bit line                         Ground
   B                                                                      Ground

                                            Bit line                                                    Bit line
                                                                          Address
                                               B                                                           B
                                                                           line
      (a) Dynamic RAM (DRAM) cell                                (b) Static RAM (SRAM) cell
Figure 5.2 Typical Memory Cell Structures
```


## PDF page 185

```text
             Although the DRAM cell is used to store a single bit (0 or 1), it is essentially
       an analog device. The capacitor can store any charge value within a range; a thresh-
       old value determines whether the charge is interpreted as 1 or 0.
       STATIC RAM In contrast, a static RAM (SRAM) is a digital device that uses the
       same logic elements used in the processor. In a SRAM, binary values are stored
       using traditional flip-flop logic-gate configurations (see Chapter 20 for a description
       of flip-flops). A static RAM will hold its data as long as power is supplied to it.
              Figure 5.2b is a typical SRAM structure for an individual cell. Four transistors
       (T1,T2,T3,T4) are cross connected in an arrangement that produces a stable logic state.
       In logic state 1, point C1 is high and point C2 is low; in this state,T1 and T4 are off and T2
       and T3 are on.1 In logic state 0, point C1 is low and point C2 is high; in this state, T1 and
       T4 are on and T2 and T3 are off. Both states are stable as long as the direct current (dc)
       voltage is applied. Unlike the DRAM, no refresh is needed to retain data.
              As in the DRAM, the SRAM address line is used to open or close a switch.
       The address line controls two transistors (T5 and T6). When a signal is applied to this
       line, the two transistors are switched on, allowing a read or write operation. For a
       write operation, the desired bit value is applied to line B, while its complement is ap-
       plied to line B. This forces the four transistors (T1, T2, T3, T4) into the proper state.
       For a read operation, the bit value is read from line B.
       SRAM VERSUS DRAM Both static and dynamic RAMs are volatile; that is, power
       must be continuously supplied to the memory to preserve the bit values. A dynamic
       memory cell is simpler and smaller than a static memory cell. Thus, a DRAM is more
       dense (smaller cells = more cells per unit area) and less expensive than a corre-
       sponding SRAM. On the other hand, a DRAM requires the supporting refresh cir-
       cuitry. For larger memories, the fixed cost of the refresh circuitry is more than
       compensated for by the smaller variable cost of DRAM cells. Thus, DRAMs tend to
       be favored for large memory requirements. A final point is that SRAMs are generally
       somewhat faster than DRAMs. Because of these relative characteristics, SRAM is
       used for cache memory (both on and off chip), and DRAM is used for main memory.

       Types of ROM
       As the name suggests, a read-only memory (ROM) contains a permanent pattern of
       data that cannot be changed. A ROM is nonvolatile; that is, no power source is re-
       quired to maintain the bit values in memory. While it is possible to read a ROM, it is
       not possible to write new data into it. An important application of ROMs is micro-
       programming, discussed in Part Four. Other potential applications include
           • Library subroutines for frequently wanted functions
           • System programs
           • Function tables
       For a modest-sized requirement, the advantage of ROM is that the data or program
       is permanently in main memory and need never be loaded from a secondary stor-
       age device.

       1
        The circles at the head of T3 and T4 indicate signal negation.
```


## PDF page 186

```text
     A ROM is created like any other integrated circuit chip, with the data actually
wired into the chip as part of the fabrication process. This presents two problems:
   • The data insertion step includes a relatively large fixed cost, whether one or
     thousands of copies of a particular ROM are fabricated.
   • There is no room for error. If one bit is wrong, the whole batch of ROMs must
     be thrown out.
       When only a small number of ROMs with a particular memory content is
needed, a less expensive alternative is the programmable ROM (PROM). Like the
ROM, the PROM is nonvolatile and may be written into only once. For the PROM,
the writing process is performed electrically and may be performed by a supplier or
customer at a time later than the original chip fabrication. Special equipment is re-
quired for the writing or “programming” process. PROMs provide flexibility and
convenience. The ROM remains attractive for high-volume production runs.
       Another variation on read-only memory is the read-mostly memory, which is
useful for applications in which read operations are far more frequent than write
operations but for which nonvolatile storage is required. There are three common
forms of read-mostly memory: EPROM, EEPROM, and flash memory.
       The optically erasable programmable read-only memory (EPROM) is read
and written electrically, as with PROM. However, before a write operation, all the
storage cells must be erased to the same initial state by exposure of the packaged
chip to ultraviolet radiation. Erasure is performed by shining an intense ultraviolet
light through a window that is designed into the memory chip. This erasure process
can be performed repeatedly; each erasure can take as much as 20 minutes to per-
form. Thus, the EPROM can be altered multiple times and, like the ROM and
PROM, holds its data virtually indefinitely. For comparable amounts of storage, the
EPROM is more expensive than PROM, but it has the advantage of the multiple up-
date capability.
       A more attractive form of read-mostly memory is electrically erasable pro-
grammable read-only memory (EEPROM). This is a read-mostly memory that can
be written into at any time without erasing prior contents; only the byte or bytes ad-
dressed are updated. The write operation takes considerably longer than the read
operation, on the order of several hundred microseconds per byte. The EEPROM
combines the advantage of nonvolatility with the flexibility of being updatable in
place, using ordinary bus control, address, and data lines. EEPROM is more expen-
sive than EPROM and also is less dense, supporting fewer bits per chip.
       Another form of semiconductor memory is flash memory (so named because
of the speed with which it can be reprogrammed). First introduced in the mid-1980s,
flash memory is intermediate between EPROM and EEPROM in both cost and
functionality. Like EEPROM, flash memory uses an electrical erasing technology.
An entire flash memory can be erased in one or a few seconds, which is much faster
than EPROM. In addition, it is possible to erase just blocks of memory rather than an
entire chip. Flash memory gets its name because the microchip is organized so that a
section of memory cells are erased in a single action or “flash.” However, flash mem-
ory does not provide byte-level erasure. Like EPROM, flash memory uses only one
transistor per bit, and so achieves the high density (compared with EEPROM) of
EPROM.
```


## PDF page 187

```text
       Chip Logic
       As with other integrated circuit products, semiconductor memory comes in pack-
       aged chips (Figure 2.7). Each chip contains an array of memory cells.
             In the memory hierarchy as a whole, we saw that there are trade-offs among
       speed, capacity, and cost. These trade-offs also exist when we consider the organization
       of memory cells and functional logic on a chip. For semiconductor memories, one of the
       key design issues is the number of bits of data that may be read/written at a time.At one
       extreme is an organization in which the physical arrangement of cells in the array is the
       same as the logical arrangement (as perceived by the processor) of words in memory.
       The array is organized into W words of B bits each. For example, a 16-Mbit chip could
       be organized as 1M 16-bit words.At the other extreme is the so-called 1-bit-per-chip or-
       ganization, in which data are read/written 1 bit at a time. We will illustrate memory chip
       organization with a DRAM; ROM organization is similar, though simpler.
             Figure 5.3 shows a typical organization of a 16-Mbit DRAM. In this case, 4 bits
       are read or written at a time. Logically, the memory array is organized as four square
       arrays of 2048 by 2048 elements. Various physical arrangements are possible. In any
       case, the elements of the array are connected by both horizontal (row) and vertical
       (column) lines. Each horizontal line connects to the Select terminal of each cell in its
       row; each vertical line connects to the Data-In/Sense terminal of each cell in its column.
             Address lines supply the address of the word to be selected. A total of log2 W
       lines are needed. In our example, 11 address lines are needed to select one of 2048
       rows. These 11 lines are fed into a row decoder, which has 11 lines of input and 2048
       lines for output. The logic of the decoder activates a single one of the 2048 outputs
       depending on the bit pattern on the 11 input lines (211 = 2048).
             An additional 11 address lines select one of 2048 columns of 4 bits per column.
       Four data lines are used for the input and output of 4 bits to and from a data buffer.
       On input (write), the bit driver of each bit line is activated for a 1 or 0 according to
       the value of the corresponding data line. On output (read), the value of each bit line
       is passed through a sense amplifier and presented to the data lines. The row line se-
       lects which row of cells is used for reading or writing.
             Because only 4 bits are read/written to this DRAM, there must be multiple
       DRAMs connected to the memory controller to read/write a word of data to the bus.
             Note that there are only 11 address lines (A0–A10), half the number you
       would expect for a 2048 * 2048 array. This is done to save on the number of pins.
       The 22 required address lines are passed through select logic external to the chip
       and multiplexed onto the 11 address lines. First, 11 address signals are passed to the
       chip to define the row address of the array, and then the other 11 address signals are
       presented for the column address. These signals are accompanied by row address se-
       lect (RAS) and column address select (CAS) signals to provide timing to the chip.
             The write enable (WE) and output enable (OE) pins determine whether a
       write or read operation is performed. Two other pins, not shown in Figure 5.3, are
       ground (Vss) and a voltage source (Vcc).
             As an aside, multiplexed addressing plus the use of square arrays result in a
       quadrupling of memory size with each new generation of memory chips. One more
       pin devoted to addressing doubles the number of rows and columns, and so the size
       of the chip memory grows by a factor of 4.
```


## PDF page 188

```text
                                                    RAS CAS       WE    OE



                                                      Timing and control




                       Refresh           MUX
                       counter




                         Row                         Row
                                                              •          Memory array
                       address                        de-
      A0                                                      •        (2048  2048  4)
                        buffer                       coder
      A1                                                      •

        •
        •
        •                                                                      • • •
                                                                                            Data input
      A10              Column                                                                buffer       D1
                       address                                          Refresh circuitry                 D2
                                                                                                          D3
                        buffer                                                              Data output   D4
                                                                                              buffer
                                                                        Column decoder


      Figure 5.3 Typical 16 Megabit DRAM (4M * 4)
165
```


## PDF page 189

```text
             Figure 5.3 also indicates the inclusion of refresh circuitry. All DRAMs require a
       refresh operation.A simple technique for refreshing is, in effect, to disable the DRAM
       chip while all data cells are refreshed. The refresh counter steps through all of the row
       values. For each row, the output lines from the refresh counter are supplied to the row
       decoder and the RAS line is activated.The data are read out and written back into the
       same location. This causes each cell in the row to be refreshed.

       Chip Packaging
       As was mentioned in Chapter 2, an integrated circuit is mounted on a package that
       contains pins for connection to the outside world.
              Figure 5.4a shows an example EPROM package, which is an 8-Mbit chip orga-
       nized as 1M * 8. In this case, the organization is treated as a one-word-per-chip
       package. The package includes 32 pins, which is one of the standard chip package
       sizes. The pins support the following signal lines:
          • The address of the word being accessed. For 1M words, a total of 20 (220 = 1M)
            pins are needed (A0–A19).
          • The data to be read out, consisting of 8 lines (D0–D7).
          • The power supply to the chip (Vcc).
          • A ground pin (Vss).
          • A chip enable (CE) pin. Because there may be more than one memory chip,
            each of which is connected to the same address bus, the CE pin is used to indi-
            cate whether or not the address is valid for this chip. The CE pin is activated by




         A19       1             32      Vcc             Vcc       1             24      Vss
                        1M  8                                          4M  4
         A16       2             31      A18              D1       2             23      D4
         A15       3             30      A17              D2       3             22      D3
         A12       4             29      A14             WE        4             21      CAS
          A7       5             28      A13             RAS       5             20      OE
          A6       6             27      A8               NC       6 24-Pin Dip 19       A9
          A5       7             26      A9              A10       7     0.6"    18      A8
          A4       8             25      A11              A0       8             17      A7
          A3       9 32-Pin Dip 24       Vpp              A1       9             16      A6
          A2       10            23      A10              A2       10            15      A5
                         0.6"
          A1       11            22      CE               A3       11            14      A4
          A0       12            21      D7              Vcc       12 Top View 13        Vss
          D0       13            20      D6
          D1       14            19      D5
          D2       15            18      D4
         Vss       16 Top View 17        D3

                   (a) 8-Mbit EPROM                                (b) 16-Mbit DRAM
         Figure 5.4 Typical Memory Package Pins and Signals
```


## PDF page 190

```text
     logic connected to the higher-order bits of the address bus (i.e., address bits
     above A19). The use of this signal is illustrated presently.
   • A program voltage (Vpp) that is supplied during programming (write operations).
      A typical DRAM pin configuration is shown in Figure 5.4b, for a 16-Mbit chip
organized as 4M * 4. There are several differences from a ROM chip. Because a
RAM can be updated, the data pins are input/output. The write enable (WE) and
output enable (OE) pins indicate whether this is a write or read operation. Because
the DRAM is accessed by row and column, and the address is multiplexed, only 11
address pins are needed to specify the 4M row/column combinations (211 * 211 =
222 = 4M). The functions of the row address select (RAS) and column address se-
lect (CAS) pins were discussed previously. Finally, the no connect (NC) pin is pro-
vided so that there are an even number of pins.

Module Organization
If a RAM chip contains only 1 bit per word, then clearly we will need at least a num-
ber of chips equal to the number of bits per word. As an example, Figure 5.5 shows



                                                     512 words by
                                       Decode 1 of




     Memory address                                    512 bits
                                          512




     register (MBR)                                    Chip #1
                      •
                      •
                      •
           9                                          Decode 1 of
                                                     512 bit-sense   Memory buffer
                          •
                          •                                          register (MBR)
                          •
                                                                           1
                                                                           2
           9
                                                                           3
                                                                     •     4
                                                                     •
                                                                     •     5
                                                                           6
                                                                           7
                                                                           8




                                                     512 words by
                                       Decode 1 of




                                                       512 bits
                                          512




                                                       Chip #1




                                                      Decode 1 of
                                                     512 bit-sense


     Figure 5.5   256-KByte Memory Organization
```


## PDF page 191

```text
          Memory
          address
          register
          (MAR)




                               1/512




                                                   1/512
                                        A1                  B1                  C1                  D1
                                                                                                            Memory
             9                                                                                              buffer
                                       1/512               1/512
                                                                                                            register
                           E                   E                           E                  E             (MBR)
                                                                   Bit 1                                       1
             9                         A2                  B2                                                  2
                                                                               All chips 512 words by
                                                                               512 bits. 2-terminal cells
             2                   A7
                                  1/512                                                                        7
                                                           B7                   C7                  D7
                                                                                                               8
                   Group   E
        Chip         A
        group        B
                     C
                               1/512




        enable       D                  A8                 B8                   C8                  D8
        Select 1
        of 4                           1/512               1/512
        groups
                           E                   E                           E                  E
                                                                   Bit 8
        Figure 5.6 1-Mbyte Memory Organization

       how a memory module consisting of 256K 8-bit words could be organized. For 256K
       words, an 18-bit address is needed and is supplied to the module from some external
       source (e.g., the address lines of a bus to which the module is attached). The address
       is presented to 8 256K * 1-bit chips, each of which provides the input/output of 1 bit.
             This organization works as long as the size of memory equals the number of
       bits per chip. In the case in which larger memory is required, an array of chips is
       needed. Figure 5.6 shows the possible organization of a memory consisting of 1M
       word by 8 bits per word. In this case, we have four columns of chips, each column
       containing 256K words arranged as in Figure 5.5. For 1M word, 20 address lines are
       needed. The 18 least significant bits are routed to all 32 modules. The high-order
       2 bits are input to a group select logic module that sends a chip enable signal to one
       of the four columns of modules.




                                                                                 Interleaved Memory Simulator

       Interleaved Memory
       Main memory is composed of a collection of DRAM memory chips.A number of chips
       can be grouped together to form a memory bank. It is possible to organize the memory
       banks in a way known as interleaved memory. Each bank is independently able to ser-
       vice a memory read or write request, so that a system with K banks can service K re-
       quests simultaneously, increasing memory read or write rates by a factor of K. If
       consecutive words of memory are stored in different banks, then the transfer of a block
       of memory is speeded up. Appendix E explores the topic of interleaved memory.
```


## PDF page 192

```text
5.2 ERROR CORRECTION

   A semiconductor memory system is subject to errors. These can be categorized as
   hard failures and soft errors. A hard failure is a permanent physical defect so that
   the memory cell or cells affected cannot reliably store data but become stuck at 0 or
   1 or switch erratically between 0 and 1. Hard errors can be caused by harsh environ-
   mental abuse, manufacturing defects, and wear. A soft error is a random, nondestruc-
   tive event that alters the contents of one or more memory cells without damaging the
   memory. Soft errors can be caused by power supply problems or alpha particles.
   These particles result from radioactive decay and are distressingly common because
   radioactive nuclei are found in small quantities in nearly all materials. Both hard
   and soft errors are clearly undesirable, and most modern main memory systems in-
   clude logic for both detecting and correcting errors.
         Figure 5.7 illustrates in general terms how the process is carried out. When
   data are to be read into memory, a calculation, depicted as a function f, is performed
   on the data to produce a code. Both the code and the data are stored. Thus, if an
   M-bit word of data is to be stored and the code is of length K bits, then the actual
   size of the stored word is M + K bits.
         When the previously stored word is read out, the code is used to detect and pos-
   sibly correct errors. A new set of K code bits is generated from the M data bits and
   compared with the fetched code bits. The comparison yields one of three results:
      • No errors are detected. The fetched data bits are sent out.
      • An error is detected, and it is possible to correct the error. The data bits plus
        error correction bits are fed into a corrector, which produces a corrected set of
        M bits to be sent out.
      • An error is detected, but it is not possible to correct it.This condition is reported.
         Codes that operate in this fashion are referred to as error-correcting codes. A code
   is characterized by the number of bit errors in a word that it can correct and detect.

       Error signal




       Data out               M
                                                   Corrector




       Data in                M                   M                       K
                                                                 f

                              K        Memory     K                              Compare
                        f


      Figure 5.7      Error-Correcting Code Function
```


## PDF page 193

```text
                       (a)       A            B     (b)



                                     1                     1       1       0
                                     1                             1
                                 1        0                    1       0

                                                                   0



                                     C
                       (c)                          (d)


                             1       1        0            1       1       0
                                     1                             1
                                 0        0                    0       0

                                     0                             0




                      Figure 5.8 Hamming Error-Correcting Code



             The simplest of the error-correcting codes is the Hamming code devised by
       Richard Hamming at Bell Laboratories. Figure 5.8 uses Venn diagrams to illustrate
       the use of this code on 4-bit words (M = 4). With three intersecting circles, there are
       seven compartments. We assign the 4 data bits to the inner compartments (Fig-
       ure 5.8a). The remaining compartments are filled with what are called parity bits.
       Each parity bit is chosen so that the total number of 1s in its circle is even (Fig-
       ure 5.8b). Thus, because circle A includes three data 1s, the parity bit in that circle is
       set to 1. Now, if an error changes one of the data bits (Figure 5.8c), it is easily found.
       By checking the parity bits, discrepancies are found in circle A and circle C but not
       in circle B. Only one of the seven compartments is in A and C but not B. The error
       can therefore be corrected by changing that bit.
             To clarify the concepts involved, we will develop a code that can detect and
       correct single-bit errors in 8-bit words.
             To start, let us determine how long the code must be. Referring to Figure 5.7,
       the comparison logic receives as input two K-bit values. A bit-by-bit comparison is
       done by taking the exclusive-OR of the two inputs. The result is called the syndrome
       word. Thus, each bit of the syndrome is 0 or 1 according to if there is or is not a
       match in that bit position for the two inputs.
             The syndrome word is therefore K bits wide and has a range between 0 and
       2K - 1. The value 0 indicates that no error was detected, leaving 2K - 1 values to
       indicate, if there is an error, which bit was in error. Now, because an error could
       occur on any of the M data bits or K check bits, we must have
                                         2K - 1 Ú M + K
```


## PDF page 194

```text
   Table 5.2 Increase in Word Length with Error Correction

                                                                              Single-Error Correction/
                                   Single-Error Correction                    Double-Error Detection
     Data Bits                  Check Bits          % Increase             Check Bits          % Increase
              8                     4                 50                       5                      62.5
             16                     5                 31.25                    6                      37.5
             32                     6                 18.75                    7                      21.875
             64                     7                 10.94                    8                      12.5
         128                        8                  6.25                    9                       7.03
         256                        9                  3.52                   10                       3.91


      This inequality gives the number of bits needed to correct a single bit error in a word
      containing M data bits. For example, for a word of 8 data bits (M = 8), we have
             • K = 3: 23 - 1 6 8 + 3
             • K = 4: 24 - 1 7 8 + 4
      Thus, eight data bits require four check bits. The first three columns of Table 5.2 lists
      the number of check bits required for various data word lengths.
           For convenience, we would like to generate a 4-bit syndrome for an 8-bit data
      word with the following characteristics:
             • If the syndrome contains all 0s, no error has been detected.
             • If the syndrome contains one and only one bit set to 1, then an error has oc-
               curred in one of the 4 check bits. No correction is needed.
             • If the syndrome contains more than one bit set to 1, then the numerical value
               of the syndrome indicates the position of the data bit in error. This data bit is
               inverted for correction.
             To achieve these characteristics, the data and check bits are arranged into a
      12-bit word as depicted in Figure 5.9. The bit positions are numbered from 1 to 12.
      Those bit positions whose position numbers are powers of 2 are designated as check
      bits. The check bits are calculated as follows, where the symbol { designates the ex-
      clusive-OR operation:
                          C1 = D1 { D2 {      D4 { D5 {      D7
                          C2 = D1 {      D3 { D4 {      D6 { D7
                          C4 =      D2 { D3 { D4 {                D8
                          C8 =                     D5 { D6 { D7 { D8

 Bit
                  12      11      10     9      8       7        6     5        4        3      2            1
 position
 Position
                  1100   1011    1010   1001   1000   0111    0110    0101    0100      0011   0010     0001
 number
 Data bit         D8     D7       D6     D5            D4     D3       D2               D1
 Check bit                                     C8                              C4              C2        C1

Figure 5.9 Layout of Data Bits and Check Bits
```


## PDF page 195

```text
               Each check bit operates on every data bit whose position number contains a 1
        in the same bit position as the position number of that check bit. Thus, data bit posi-
        tions 3, 5, 7, 9, and 11 (D1, D2, D4, D5, D7) all contain a 1 in the least significant bit
        of their position number as does C1; bit positions 3, 6, 7, 10, and 11 all contain a 1 in
        the second bit position, as does C2; and so on. Looked at another way, bit position n
        is checked by those bits Ci such that g i = n. For example, position 7 is checked by
        bits in position 4, 2, and 1; and 7 = 4 + 2 + 1.
               Let us verify that this scheme works with an example. Assume that the 8-bit
        input word is 00111001, with data bit D1 in the rightmost position. The calculations
        are as follows:
                                    C1 = 1 { 0 { 1 { 1 { 0 = 1
                                    C2 = 1 { 0 { 1 { 1 { 0 = 1
                                    C4 = 0 { 0 { 1 { 0 = 1
                                    C8 = 1 { 1 { 0 { 0 = 0
        Suppose now that data bit 3 sustains an error and is changed from 0 to 1. When the
        check bits are recalculated, we have
                                    C1 = 1 { 0 { 1 { 1 { 0 = 1
                                    C2 = 1 { 1 { 1 { 1 { 0 = 0
                                    C4 = 0 { 1 { 1 { 0 = 0
                                    C8 = 1 { 1 { 0 { 0 = 0
        When the new check bits are compared with the old check bits, the syndrome word is
        formed:
                                        C8         C4        C2     C1
                                         0          1         1      1
                                      { 0           0         0      1
                                         0          1        1      0
        The result is 0110, indicating that bit position 6, which contains data bit 3, is in error.
              Figure 5.10 illustrates the preceding calculation. The data and check bits are po-
        sitioned properly in the 12-bit word. Four of the data bits have a value 1 (shaded in the

  Bit
               12      11     10      9      8          7          6      5      4      3      2      1
  position
  Position
               1100   1011   1010    1001   1000    0111          0110   0101   0100   0011   0010   0001
  number
  Data bit     D8     D7     D6      D5                 D4        D3     D2            D1
  Check bit                                 C8                                  C4            C2     C1
  Word          0      0      1       1      0          1          0      0      1      1      1      1
  stored as
  Word
  fetched as    0      0      1       1      0          1          1      0      1      1      1      1
  Position     1100   1011   1010    1001   1000    0111          0110   0101   0100   0011   0010   0001
  number
  Check bit                                  0                                   0             0      1

 Figure 5.10 Check Bit Calculation
```


## PDF page 196

```text
             (a)                       (b)                        (c)

                           0                          0                         0
                                              0               1         1               1
                           1                          1                         0
                       1       0                  1       0                 1       0

                                                      0                         0
                                         1                          1

             (d)                       (e)                        (f)

                           0                          0                         0
                   1               1          1               1         1               1
                           0                          0                         0
                       1       0                  1       1                 1       1

                           0                          0                         0
               1                         1                          1

            Figure 5.11 Hamming SEC-DEC Code


   table), and their bit position values are XORed to produce the Hamming code 0111,
   which forms the four check digits.The entire block that is stored is 001101001111. Sup-
   pose now that data bit 3, in bit position 6, sustains an error and is changed from 0 to 1.
   The resulting block is 001101101111, with a Hamming code of 0111. An XOR of the
   Hamming code and all of the bit position values for nonzero data bits results in 0110.
   The nonzero result detects an error and indicates that the error is in bit position 6.
         The code just described is known as a single-error-correcting (SEC) code.
   More commonly, semiconductor memory is equipped with a single-error-correcting,
   double-error-detecting (SEC-DED) code. As Table 5.2 shows, such codes require
   one additional bit compared with SEC codes.
         Figure 5.11 illustrates how such a code works, again with a 4-bit data word. The
   sequence shows that if two errors occur (Figure 5.11c), the checking procedure goes
   astray (d) and worsens the problem by creating a third error (e). To overcome the
   problem, an eighth bit is added that is set so that the total number of 1s in the dia-
   gram is even. The extra parity bit catches the error (f).
         An error-correcting code enhances the reliability of the memory at the cost of
   added complexity. With a 1-bit-per-chip organization, an SEC-DED code is generally
   considered adequate. For example, the IBM 30xx implementations used an 8-bit SEC-
   DED code for each 64 bits of data in main memory.Thus, the size of main memory is ac-
   tually about 12% larger than is apparent to the user. The VAX computers used a 7-bit
   SEC-DED for each 32 bits of memory, for a 22% overhead. A number of contempo-
   rary DRAMs use 9 check bits for each 128 bits of data, for a 7% overhead [SHAR97].


5.3 ADVANCED DRAM ORGANIZATION

   As discussed in Chapter 2, one of the most critical system bottlenecks when using
   high-performance processors is the interface to main internal memory. This interface
   is the most important pathway in the entire computer system. The basic building
```


## PDF page 197

```text
       Table 5.3 Performance Comparison of Some DRAM Alternatives

                      Clock Frequency      Transfer Rate
                          (MHz)               (GB/s)        Access Time (ns)    Pin Count

        SDRAM                166                1.3                18               168
        DDR                  200                3.2                12.5             184
        RDRAM                600                4.8                12               162



       block of main memory remains the DRAM chip, as it has for decades; until recently,
       there had been no significant changes in DRAM architecture since the early 1970s.
       The traditional DRAM chip is constrained both by its internal architecture and by its
       interface to the processor’s memory bus.
             We have seen that one attack on the performance problem of DRAM main
       memory has been to insert one or more levels of high-speed SRAM cache be-
       tween the DRAM main memory and the processor. But SRAM is much costlier
       than DRAM, and expanding cache size beyond a certain point yields diminishing
       returns.
             In recent years, a number of enhancements to the basic DRAM architecture
       have been explored, and some of these are now on the market. The schemes that
       currently dominate the market are SDRAM, DDR-DRAM, and RDRAM. Table 5.3
       provides a performance comparison. CDRAM has also received considerable atten-
       tion. We examine each of these approaches in this section.

       Synchronous DRAM
       One of the most widely used forms of DRAM is the synchronous DRAM
       (SDRAM) [VOGL94]. Unlike the traditional DRAM, which is asynchronous, the
       SDRAM exchanges data with the processor synchronized to an external clock sig-
       nal and running at the full speed of the processor/memory bus without imposing
       wait states.
              In a typical DRAM, the processor presents addresses and control levels to
       the memory, indicating that a set of data at a particular location in memory should
       be either read from or written into the DRAM. After a delay, the access time, the
       DRAM either writes or reads the data. During the access-time delay, the DRAM
       performs various internal functions, such as activating the high capacitance of the
       row and column lines, sensing the data, and routing the data out through the out-
       put buffers. The processor must simply wait through this delay, slowing system
       performance.
              With synchronous access, the DRAM moves data in and out under control of
       the system clock. The processor or other master issues the instruction and address
       information, which is latched by the DRAM. The DRAM then responds after a set
       number of clock cycles. Meanwhile, the master can safely do other tasks while the
       SDRAM is processing the request.
              Figure 5.12 shows the internal logic of IBM’s 64-Mb SDRAM [IBM01], which
       is typical of SDRAM organization, and Table 5.4 defines the various pin assignments.
```


## PDF page 198

```text
      CKE           CKE buffer

                                                                                    Column decoder                       Column decoder

      CLK           CLK buffer




                                                                      Row decoder




                                                                                                           Row decoder
                                                                                      Cell array                           Cell array
                                                                                    memory bank 0                        memory bank 1
                                                                                     (2 Mb  8)                           (2 Mb  8)
           A0                                                                          DRAM                                 DRAM
           A1
           A2
                          Address buffers (14)



           A3                                                                       Sense amplifiers                     Sense amplifiers
           A4
           A5
           A6
           A7
           A8




                                                                  generator
                                                                   Control
           A9                                                                                                                                                  DQ0




                                                                    signal




                                                                                                                                            Data I/O buffers
          A11                                                                                                                                                  DQ1




                                                                                                       Data control
                                                                                                        circuitry
          A12                                                                                                                                                  DQ2
          A13
                                                                                                                                                               DQ3
          A10
                                                                                                                                                               DQ4
                                                                                                                                                               DQ5
                                                                                                                                                               DQ6
                                                                                                                                                               DQ7
                                                                      MR
                                                 CAC
                     RC




                                                                                                                                            DQM

                                                                                    Column decoder                       Column decoder
                                                                                                                                                 CAC  Column address
                                                                      Row decoder




                                                                                                           Row decoder
                                                                                                                                                       counter
                                                                                      Cell array                           Cell array            MR  Mode register
                                                       Command




                          CS
                                                        decoder




                                                                                    memory bank 2                        memory bank 3           RC  Refresh counter
                      RAS                                                            (2 Mb  8)                           (2 Mb  8)
                                                                                       DRAM                                 DRAM
                      CAS
                       WE
                                                                                    Sense amplifiers                     Sense amplifiers

      Figure 5.12     Synchronous Dynamic RAM (SDRAM)
175
```


## PDF page 199

```text
                     Table 5.4 SDRAM Pin Assignments

                       A0 to A13                             Address inputs

                       CLK                                   Clock input
                       CKE                                   Clock enable
                       CS                                    Chip select
                       RAS                                   Row address strobe
                       CAS                                   Column address strobe
                       WE                                    Write enable
                       DQ0 to DQ7                            Data input/output
                       DQM                                   Data mask



       The SDRAM employs a burst mode to eliminate the address setup time and row and
       column line precharge time after the first access. In burst mode, a series of data bits
       can be clocked out rapidly after the first bit has been accessed. This mode is useful
       when all the bits to be accessed are in sequence and in the same row of the array as
       the initial access. In addition, the SDRAM has a multiple-bank internal architecture
       that improves opportunities for on-chip parallelism.
              The mode register and associated control logic is another key feature differen-
       tiating SDRAMs from conventional DRAMs. It provides a mechanism to customize
       the SDRAM to suit specific system needs. The mode register specifies the burst
       length, which is the number of separate units of data synchronously fed onto the
       bus. The register also allows the programmer to adjust the latency between receipt
       of a read request and the beginning of data transfer.
              The SDRAM performs best when it is transferring large blocks of data seri-
       ally, such as for applications like word processing, spreadsheets, and multimedia.
              Figure 5.13 shows an example of SDRAM operation. In this case, the burst
       length is 4 and the latency is 2. The burst read command is initiated by having CS
       and CAS low while holding RAS and WE high at the rising edge of the clock. The
       address inputs determine the starting column address for the burst, and the mode
       register sets the type of burst (sequential or interleave) and the burst length (1, 2, 4,
       8, full page). The delay from the start of the command to when the data from the
       first cell appears on the outputs is equal to the value of the CAS latency that is set in
       the mode register.


             T0      T1       T2       T3         T4        T5        T6         T7    T8

       CLK

 COMMAND READ A       NOP      NOP      NOP       NOP       NOP       NOP        NOP   NOP



       DQs                              DOUT A0   DOUT A1   DOUT A2   DOUT A3


 Figure 5.13 SDRAM Read Timing (burst length = 4, CAS latency = 2)
```


## PDF page 200

```text
          There is now an enhanced version of SDRAM, known as double data rate
       SDRAM (DDR-SDRAM) that overcomes the once-per-cycle limitation. DDR-
       SDRAM can send data to the processor twice per clock cycle.


       Rambus DRAM
       RDRAM, developed by Rambus [FARM92, CRIS97], has been adopted by Intel for
       its Pentium and Itanium processors. It has become the main competitor to SDRAM.
       RDRAM chips are vertical packages, with all pins on one side. The chip exchanges
       data with the processor over 28 wires no more than 12 centimeters long. The bus can
       address up to 320 RDRAM chips and is rated at 1.6 GBps.
              The special RDRAM bus delivers address and control information using an
       asynchronous block-oriented protocol. After an initial 480 ns access time, this pro-
       duces the 1.6 GBps data rate. What makes this speed possible is the bus itself,
       which defines impedances, clocking, and signals very precisely. Rather than being
       controlled by the explicit RAS, CAS, R/W, and CE signals used in conventional
       DRAMs, an RDRAM gets a memory request over the high-speed bus. This re-
       quest contains the desired address, the type of operation, and the number of bytes
       in the operation.
              Figure 5.14 illustrates the RDRAM layout. The configuration consists of a
       controller and a number of RDRAM modules connected via a common bus. The
       controller is at one end of the configuration, and the far end of the bus is a par-
       allel termination of the bus lines. The bus includes 18 data lines (16 actual data,
       two parity) cycling at twice the clock rate; that is, 1 bit is sent at the leading and
       following edge of each clock signal. This results in a signal rate on each data line
       of 800 Mbps. There is a separate set of 8 lines (RC) used for address and control
       signals. There is also a clock signal that starts at the far end from the controller
       propagates to the controller end and then loops back. A RDRAM module sends
       data to the controller synchronously to the clock to master, and the controller
       sends data to an RDRAM synchronously with the clock signal in the opposite
       direction. The remaining bus lines include a reference voltage, ground, and
       power source.




       Controller
                            RDRAM 1     RDRAM 2     •••    RDRAM n
                                                                                        Vterm
                    INITo
INIT
                                                    •••
                                                                      Bus data [18:0]
                                                                      RC [7:0]
                                                                      RClk [2]
                                                                      TClk [2]
                                                                      Vref
                                                                      Gnd (32/18)
                                                                      Vd(4)

Figure 5.14 RDRAM Structure
```


## PDF page 201

```text
       DDR SDRAM
       SDRAM is limited by the fact that it can only send data to the processor once per
       bus clock cycle. A new version of SDRAM, referred to as double-data-rate SDRAM
       can send data twice per clock cycle, once on the rising edge of the clock pulse and
       once on the falling edge.
              DDR DRAM was developed by the JEDEC Solid State Technology Associa-
       tion, the Electronic Industries Alliance’s semiconductor-engineering-standardization
       body. Numerous companies make DDR chips, which are widely used in desktop
       computers and servers.
              Figure 5.15 shows the basic timing for a DDR read. The data transfer is syn-
       chronized to both the rising and falling edge of the clock. It is also synchronized to a
       bidirectional data strobe (DQS) signal that is provided by the memory controller
       during a read and by the DRAM during a write. In typical implementations the
       DQS is ignored during the read. An explanation of the use of DQS on writes is
       beyond our scope; see [JACO08] for details.



                Clock




                 RAS




                 CAS




                         Row              Column
              Address
                        address           address




                  DQ                                         Valid Valid Valid Valid
                                                             data data data data




                DQS




                 RAS = Row address select
                 CAS = Column address select
                 DQ = Data (in or out)
                 DQS = DQ select

              Figure 5.15   DDR SDRAM Road Timing
```


## PDF page 202

```text
         There have been two generations of improvement to the DDR technology.
   DDR2 increases the data transfer rate by increasing the operational frequency of the
   RAM chip and by increasing the prefetch buffer from 2 bits to 4 bits per chip. The
   prefetch buffer is a memory cache located on the RAM chip. The buffer enables
   the RAM chip to preposition bits to be placed on the data base as rapidly as possi-
   ble. DDR3, introduced in 2007, increases the prefetch buffer size to 8 bits.
         Theoretically, a DDR module can transfer data at a clock rate in the range of
   200 to 600 MHz; a DDR2 module transfers at a clock rate of 400 to 1066 MHz; and
   a DDR3 module transfers at a clock rate of 800 to 1600 MHz. In practice, somewhat
   smaller rates are achieved.
         Appendix K provides more detail on DDR technology.

   Cache DRAM
   Cache DRAM (CDRAM), developed by Mitsubishi [HIDA90, ZHAN01], inte-
   grates a small SRAM cache (16 Kb) onto a generic DRAM chip.
         The SRAM on the CDRAM can be used in two ways. First, it can be used as a
   true cache, consisting of a number of 64-bit lines. The cache mode of the CDRAM is
   effective for ordinary random access to memory.
         The SRAM on the CDRAM can also be used as a buffer to support the serial
   access of a block of data. For example, to refresh a bit-mapped screen, the CDRAM
   can prefetch the data from the DRAM into the SRAM buffer. Subsequent accesses
   to the chip result in accesses solely to the SRAM.


5.4 RECOMMENDED READING AND WEB SITES

   [PRIN97] provides a comprehensive treatment of semiconductor memory technologies, in-
   cluding SRAM, DRAM, and flash memories. [SHAR97] covers the same material, with more
   emphasis on testing and reliability issues. [SHAR03] and [PRIN02] focus on advanced
   DRAM and SRAM architectures. For an in-depth look at DRAM, see [JACO08] and
   [KEET01]. [CUPP01] provides an interesting performance comparison of various DRAM
   schemes. [BEZ03] is a comprehensive introduction to flash memory technology.
          A good explanation of error-correcting codes is contained in [MCEL85]. For a deeper
   study, worthwhile book-length treatments are [ADAM91] and [BLAH83]. A readable theo-
   retical and mathematical treatment of error-correcting codes is [ASH90]. [SHAR97] contains
   a good survey of codes used in contemporary main memories.

    ADAM91 Adamek, J. Foundations of Coding. New York: Wiley, 1991.
    ASH90 Ash, R. Information Theory. New York: Dover, 1990.
    BEZ03 Bez, R.; et al. Introduction to Flash Memory. Proceedings of the IEEE,April 2003.
    BLAH83 Blahut, R. Theory and Practice of Error Control Codes. Reading, MA:
        Addison-Wesley, 1983.
    CUPP01 Cuppu, V., et al. “High Performance DRAMS in Workstation Environments.”
        IEEE Transactions on Computers, November 2001.
    JACO08 Jacob, B.; Ng, S.; and Wang, D. Memory Systems: Cache, DRAM, Disk. Boston:
        Morgan Kaufmann, 2008.
    KEET01 Keeth, B., and Baker, R. DRAM Circuit Design: A Tutorial. Piscataway, NJ:
        IEEE Press, 2001.
```


## PDF page 203

```text
         MCEL85 McEliece, R. “The Reliability of Computer Memories.” Scientific American,
             January 1985.
         PRIN97 Prince, B. Semiconductor Memories. New York: Wiley, 1997.
         PRIN02 Prince, B. Emerging Memories: Technologies and Trends. Norwell, MA: Kluwer,
             2002.
         SHAR97 Sharma, A. Semiconductor Memories: Technology, Testing, and Reliability. New
             York: IEEE Press, 1997.
         SHAR03 Sharma, A. Advanced Semiconductor Memories: Architectures, Designs, and
             Applications. New York: IEEE Press, 2003.




           Recommended Web sites:
           • The RAM Guide: Good overview of RAM technology plus a number of useful links
           • RDRAM: Another useful site for RDRAM information


 5.5 KEY TERMS, REVIEW QUESTIONS, AND PROBLEMS

Key Terms

 cache DRAM (CDRAM)               hard failure                    single-error-correcting,
 dynamic RAM (DRAM)               nonvolatile memory                 double-error-detecting
 electrically erasable program-   programmable ROM                   (SEC-DED) code
     mable ROM (EEPROM)              (PROM)                       soft error
 erasable programmable ROM        RamBus DRAM (RDRAM)             static RAM (SRAM)
     (EPROM)                      read-mostly memory              synchronous DRAM
 error correcting code (ECC)      read-only memory (ROM)             (SDRAM)
 error correction                 semiconductor memory            syndrome
 flash memory                     single-error-correcting (SEC)   volatile memory
 Hamming code                        code



        Review Questions
          5.1   What are the key properties of semiconductor memory?
          5.2   What are two senses in which the term random-access memory is used?
          5.3   What is the difference between DRAM and SRAM in terms of application?
          5.4   What is the difference between DRAM and SRAM in terms of characteristics such as
                speed, size, and cost?
          5.5   Explain why one type of RAM is considered to be analog and the other digital.
          5.6   What are some applications for ROM?
          5.7   What are the differences among EPROM, EEPROM, and flash memory?
          5.8   Explain the function of each pin in Figure 5.4b.
```


## PDF page 204

```text
           5.9   What is a parity bit?
          5.10   How is the syndrome for the Hamming code interpreted?
          5.11   How does SDRAM differ from ordinary DRAM?


          Problems
           5.1   Suggest reasons why RAMs traditionally have been organized as only 1 bit per chip
                 whereas ROMs are usually organized with multiple bits per chip.
           5.2   Consider a dynamic RAM that must be given a refresh cycle 64 times per ms. Each re-
                 fresh operation requires 150 ns; a memory cycle requires 250 ns. What percentage of
                 the memory’s total operating time must be given to refreshes?
           5.3   Figure 5.16 shows a simplified timing diagram for a DRAM read operation over a
                 bus. The access time is considered to last from t 1 to t 2. Then there is a recharge time,
                 lasting from t 2 to t 3, during which the DRAM chips will have to recharge before the
                 processor can access them again.
                 a. Assume that the access time is 60 ns and the recharge time is 40 ns. What is the
                     memory cycle time? What is the maximum data rate this DRAM can sustain, as-
                     suming a 1-bit output?
                 b. Constructing a 32-bit wide memory system using these chips yields what data
                     transfer rate?
           5.4   Figure 5.6 indicates how to construct a module of chips that can store 1 MByte based
                 on a group of four 256-Kbyte chips. Let’s say this module of chips is packaged as a
                 single 1-Mbyte chip, where the word size is 1 byte. Give a high-level chip diagram of
                 how to construct an 8-Mbyte computer memory using eight 1-Mbyte chips. Be sure to
                 show the address lines in your diagram and what the address lines are used for.
           5.5   On a typical Intel 8086-based system, connected via system bus to DRAM memory,
                 for a read operation, RAS is activated by the trailing edge of the Address Enable sig-
                 nal (Figure 3.19). However, due to propagation and other delays, RAS does not go
                 active until 50 ns after Address Enable returns to a low. Assume the latter occurs in
                 the middle of the second half of state T1 (somewhat earlier than in Figure 3.19). Data
                 are read by the processor at the end of T3. For timely presentation to the processor,
                 however, data must be provided 60 ns earlier by memory. This interval accounts for



Address
                            Row address            Column address
  lines


  RAS


  CAS




  R/W



  Data
                                                                              Data out valid
  lines
                    t1                                                 t2                        t3

Figure 5.16 Simplified DRAM Read Timing
```


## PDF page 205

```text
                          propagation delays along the data paths (from memory to processor) and processor
                          data hold time requirements. Assume a clocking rate of 10 MHz.
                          a. How fast (access time) should the DRAMs be if no wait states are to be inserted?
                          b. How many wait states do we have to insert per memory read operation if the ac-
                              cess time of the DRAMs is 150 ns?
                5.6       The memory of a particular microcomputer is built from 64K * 1 DRAMs. Accord-
                          ing to the data sheet, the cell array of the DRAM is organized into 256 rows. Each
                          row must be refreshed at least once every 4 ms. Suppose we refresh the memory on a
                          strictly periodic basis.
                          a. What is the time period between successive refresh requests?
                          b. How long a refresh address counter do we need?




      A3              1                  16       Vcc                 Operating                Inputs          Outputs
                                                                       Mode              CS     R/W       Dn       On
      CS              2                  15       A2
  R/W                 3      Signetics   14       A1                                      L       L       L         L
                                                                      Write
                               7489               A0                                      L       L       H         H
      D3              4                  13
      O3              5                  12       D0                  Read                L      H        X        Data

      D2              6         16  4   11       O0                  Inhibit             H       L       L         H
                                SRAM                                  writing             H       L       H         L
      O2              7                  10       D1
 GND                  8                   9       O1                  Store - disable     H      H        X         H
                                                                      outputs

                                                                      H  high voltage level
                                                                      L  low voltage level
                                                                      X  don’t care

                                                                                        (b) Truth table



           A0

           A1

           A2

           A3

           CS
                 n         m        l    k    j     i      h      g           f    e     d       c        b    a

       R/W

           D3

           D2

           D1

           D0    0          1       0    1    0    1      0       1           0    1     0       1        0    1

                                                        (c) Pulse train

 Figure 5.17 The Signetics 7489 SRAM
```


## PDF page 206

```text
 5.7   Figure 5.17 shows one of the early SRAMs, the 16 * 4 Signetics 7489 chip, which
       stores 16 4-bit words.
       a. List the mode of operation of the chip for each CS input pulse shown in
           Figure 5.17c.
       b. List the memory contents of word locations 0 through 6 after pulse n.
       c. What is the state of the output data leads for the input pulses h through m?
 5.8   Design a 16-bit memory of total capacity 8192 bits using SRAM chips of size 64 * 1 bit.
       Give the array configuration of the chips on the memory board showing all required
       input and output signals for assigning this memory to the lowest address space. The
       design should allow for both byte and 16-bit word accesses.
 5.9   A common unit of measure for failure rates of electronic components is the Failure
       unIT (FIT), expressed as a rate of failures per billion device hours. Another well
       known but less used measure is mean time between failures (MTBF), which is the av-
       erage time of operation of a particular component until it fails. Consider a 1 MB
       memory of a 16-bit microprocessor with 256K * 1 DRAMs. Calculate its MTBF as-
       suming 2000 FITS for each DRAM.
5.10   For the Hamming code shown in Figure 5.10, show what happens when a check bit
       rather than a data bit is in error?
5.11   Suppose an 8-bit data word stored in memory is 11000010. Using the Hamming algo-
       rithm, determine what check bits would be stored in memory with the data word.
       Show how you got your answer.
5.12   For the 8-bit word 00111001, the check bits stored with it would be 0111. Suppose
       when the word is read from memory, the check bits are calculated to be 1101. What is
       the data word that was read from memory?
5.13   How many check bits are needed if the Hamming error correction code is used to de-
       tect single bit errors in a 1024-bit data word?
5.14   Develop an SEC code for a 16-bit data word. Generate the code for the data word
       0101000000111001. Show that the code will correctly identify an error in data bit 5.
```
