# Index

Source: William Stallings, Computer Organization and Architecture, 8th edition (2010).


## PDF page 870

```text
INDEX
Access control, 298                    CPU instruction sets, 360-361,          twos complement notation,
Access time (latency), 113, 192-193          381-384, 411-413, 424-426               308-310, 312-327
Accumulator (AC), 21, 70, 354          current program status registers       Arithmetic instructions, 23-24, 353
Active secondary clustering method,          (CPSR), 472-474                  Arithmetic mean, 54
    654-655                            data types, 360-361                    Arithmetic operations (opcode),
Addition, 314-317, 334-337             embedded systems and, 46-48                 362, 365-366
 floating-point numbers, 334-337       evolution of, 48-50                    Arithmetic shift, 322, 368
 twos complement integers, 314-317     formats for memory management,         Array processor, 664, 669
Address generation sequencing,               295-298                          Assembly language, 426-428
    600-601                            I/O memory management, 293-298         Associative mapping, 129-131
Address lines, 86                      instruction format, 424-426            Associative memory, 113
Address modify instructions, 23-24     instruction-level parallelism and,     Asynchronous data transmission,
Address registers, 436                       544-552                               248-249
Addressable units, 112                 interrupt processing, 474-475          Asynchronous timing, 92-93
Addresses, 122-123, 280-282, 288-      machine instructions, 360-361,         Autoindexing, 47
    289, 294-295, 353-355                    381-384
 accumulator (AC), 354                 memory management unit                 Backward compatibility, 25
 ARM translation, 294-295                    (MMU) for, 294-295               Base address, 281
 base, 281                             memory system organization,            Base-register addressing, 406
 cache memory, 122-123                       293-294                          Base representation, 328-329
 fields, 291                           modes, 471-472                         Batch operating system (OS), 264,
 I/O memory management,                multicore computers, 699-704                 265-270
       280-281, 288-289, 294-295       operations (opcode), 381-384             job control language (JCL), 266
 logical, 281, 282                     page tables for, 294-295                 monitor (simple), 265-267
 machine instructions, 353-355         parameters for memory                    multiprogramming, 267-270
 number of, 353-355                          management, 297                  Benchmark programs, 53-56
 page tables for, 282, 294-295         processor organization, 469-475        Biased representation, 328
 partitioning, 280-281                 register organization, 472-474         Big endian ordering, 396-399
 Pentium II translation                superscalar processor design,          Bit allocation, 414-418
       mechanisms, 288-293                   544-552                          Bit-interleaved parity disk
 physical, 281, 282                    translation lookaside buffer                 performance (RAID level 3),
 relative, 282                               (TLB), 293-294                         196-198, 201-202
 spaces, 288-289                       virtual memory address                 Bit length conversion, 310-312
 virtual memory and, 291, 294-295            translation, 294-295             Bit ordering, endian, 399
Addressing modes, 304, 400-413,       Allocation, Pentium 4 processor, 543    Blade servers, 659
    496-497                           Amdahl’s law, 56-57, 690                Block multiplexor, 243
 Advanced RISC Machine (ARM),         American Standard Code for              Blocked multithreading, 648-650
       411-413                             Information Interchange            Block-level distributed parity disk
 CPU instruction sets, 304, 400-413        (ASCII), 221                             performance (RAID level 5),
 direct, 402-404                      Antidependency, 532-533                       196-198, 203
 displacement, 402-403, 405-407       Arbiter (bus controller), 90-91         Block-level parity disk performance
 immediate, 402-403                   Arbitration, 90-91, 102-104                   (RAID level 4), 196-198,
 indirect, 402-404                     interconnection method of, 90-91             202-203
 Intel x86, 408-410                    peripheral component                   Blu-ray DVD, 205, 210
 register, 402-405                           interconnection (PCI), 102-104   Books, SMP mainframes, 638-639
 register indirect, 402-403, 405      Arithmetic and logic unit (ALU),        Boolean (logic) instructions, 353
 RISC simplicity, 496-497                  15, 18, 303, 305-347, 621-624,     Booth’s algorithm, 322-324
 stack, 402-403, 407-408                   674-676                            Branch control logic sequencing
Advanced programmable interrupt        addition, 314-317, 334-337                   techniques, 597-600
    controller (APIC), 697             computer functions, 15, 306-307        Branch target buffer (BTB),
Advanced RISC Machine (ARM), 2,        development of, 18                           540-542, 547
    46-50, 143-145, 293-298, 360-      division, 324-327, 337-340             Branches, 23-24, 353, 370-371, 411,
    361, 381-384, 411-413, 424-426,    fixed-point notation, 312-327                447-448, 454-459, 501-503, 536
    469-475, 544-552, 699-704          floating-point notation, 327-342         conditional instructions, 23-24,
 access control, 298                   IBM 3090 vector facility, 674-676              370-371, 447-448
 addressing mode, 411-413              integers, 307-327                        control hazard, 454
 ARM11 MPCore, 699-704                 multiplication, 317-324, 337-340         delayed, 459, 501-503
 cache memory, 143-145                 precision considerations, 338-340        instructions, 353, 370-371, 411
 condition codes, 383-384              subtraction, 314-317, 334-337            loop buffer for, 454-455
 Cortex-A8 processor, 544-552          TI 8800 SBD, 621-624                     multiple streams for, 454


                                                                                                              763
```


## PDF page 871

```text
764     INDEX

Branches (continued)                      register file size increase           Clock (bus) cycle, 91-92
  pipelining and, 447-448, 454-459,             compared to, 490-492            Clock speed, 50-53
       501-503                            replacement algorithms, 136           Clusters, 629, 653-660
  prediction, 455-459, 536                size, 123-124, 138                      active secondary, 654-655
  prefetch target, 454                    SMP shared, 639-640                     blade servers, 659
  RISC instructions, 501-503              snoop control unit (SCU), 700,          computer architecture, 657-659
  superscalar processors, 536                   703-704                           configurations, 653-656
  unconditional instructions, 23-24,      split, 140                              design requirements, 653
       370-371                            structure, 118-121                      OS system design, 656-657
Bus arbitration technique, I/O, 232       tags, 120                               passive standby, 654-655
Bus interconnection, 15, 85-98            two-level, 151-157, 639-640             shared disk approach, 655-656
  address lines, 86                       unified, 140                            shared nothing approach, 655
  control lines, 86                       virtual (logical) performance,          SMP compared to, 659-660
  data lines, 85-86                             122-123, 151                    Commands, 99-100, 225-226
  data transfer type, 93-94               write policy, 136-138                   peripheral component
  design elements, 89-994                Call/return instructions, 377                 interconnection (PCI), 99-100
  method of arbitration, 90-91           Central processing unit (CPU),           programmed I/O, 225-226
  multiple hierarchies, 87-89                 14-15, 26-28, 68, 303-557         Commercial computers, 24-25
  PCI structure, 95-98                    addressing modes, 304, 400-413        Committing (retiring) instructions,
  structure, 85-87                        arithmetic and logic unit (ALU),           536-537
  timing, 91-93                                 15, 303, 305-347                Compact disk (CD), 203, 205-209
  width of data bus, 85-86, 93            complex instruction set computer        constant linear velocity (CLV), 207
Bus watching approach, 137                      (CISC), 483, 485, 517-518         digital versatile disk (DVD)
Byte multiplexor, 243                     component functions of, 68-69                compared to, 208-209
Byte ordering, endian, 396-399            data types, 358-361                     read-only (DC-ROM), 205-208
                                          development of, 26-28                   recordable (CD-R), 205, 208
Cache, 41                                 endian orders, 396-399                  rewritable (CD-RW), 205, 208
Cache coherence, 629, 640-645, 703-704    instruction formats, 304, 413-428     Compaction, I/O memory, 280
 directory protocols, 641-642             instruction-level parallelism, 304,   Compiler-based register
 hardware solutions, 641-642                    522-557                              optimization, 492-494
 MESI (modified, exclusive,               instruction sets, 303-304, 348-431    Complex instruction set computer
       shared, or invalid) protocol,      machine instruction, 348-358,              (CISC), 2, 483, 485, 494-500,
       642-645                                  482-487, 496                         517-518
 multicore computers, 703-704             operands, 303, 350-351, 356-358,        high-level language (HLL) and,
 parallel processing and, 629, 640-645          485-486                                485, 494-496
 problem of, 640                          operations (opcode), 303, 350,          reduced instruction set computer
 read hit/miss, 644                             362-384, 484-485                       (RISC) architecture
 snoopy protocols, 642                    processor structure and function,            compared to, 498-500, 517-518
 software solutions, 640-641                    14-15, 304, 432-479               superscalar and RISC systems
 two-level cache consistency, 645         reduced instruction set computers            compared to, 483
 write hit/miss, 644-645                        (RISC), 304, 480-521            Compound instructions, IBM 3090
Cache-coherent nonuniform memory          registers, 15, 434-440, 461-467,           vector facility, 674
    access (CC-NUMA), 660                       472-474                         Computer arithmetic, see Arithmetic
Cache DRAM (CDRAM), 179                   stacks, 390-395                            and logic unit (ALU)
Cache memory, 63, 110-157, 481,           superscalar processors, 304, 483,     Computer performance, 38-57
    490-492, 639-640, 700, 703-704              522-557                           Advanced RISC Machine
 addresses, 122-123                      Chaining, 668-669                             (ARM), 46-50
 ARM organization, 143-145, 700,         Character data operands, 357-358         Amdahl’s law, 56-57
       703-704                           Chip multiprocessing, 629, 648-653.      benchmark programs, 53-56
 design elements, 121-140                     See also Multicore computers        chip organization, 42-44
 development of, 481                      IBM Power5, 651-653                     clock speed, 50-53
 disk performance, 151                    multithreading and, 629, 648-653        designing for, 38-44
 hierarchy level, 115-116                 Pentium 4 processor, 651                embedded systems, 46-48
 high-level language (HLL)               Chips, 34-36, 42-44, 164-168             Intel x86 system, 44-46
       operations, 152-153                computer processing and, 42-44          logic-memory balance, 40-42
 high-performance computing               development of, 34-36                   microprocessor speed, 39-40
       (HPC), 121-122                     DRAM for,173-179                      Computer systems, 10-15, 63-302
 lines, 119-110, 138                      enable (CE) pin, 166-167                cache memory, 63, 110-157
 locality of reference, 151-153           EPROM package, 166-167                  external memory, 64, 184-216
 main (physical) performance,             interleaved (memory bank)               functions, 10-13, 65-83, 104-108
       122-123, 151                             memory, 168                       input/output (I/O), 64, 68, 217-258
 management unit (MMU), 122-123           internal memory and, 164-168            interconnections, 14-15, 63, 83-108
 mapping functions, 124-135               logic, 164-166                          internal memory, 64, 158-183
 multicore computers, 700, 703-704        main memory cells, 164-168              operating system (OS) support, 64,
 multilevel, 138-138                      organization, 42-44, 167-168                 259-302
 Pentium 4 organization, 140-143          packaging, 166-167                      peripheral component (PCI), 95-104
```


## PDF page 872

```text
                                                                                                       INDEX       765
 timing diagrams, 108-109                 Control unit (CU), 15, 481, 559-626      Data flow, instruction cycles, 441-444
 top-level structure, 14-15, 63, 65-109    control signals, 570-574, 577-578       Data formatting, magnetic disks,
Computers, 1-62                            execution, 570, 602-614                      186-188
 Advanced RISC Machine (ARM),              functional requirements, 569-570        Data hazards, pipelining, 453
      2, 46-50                             hardwired implementation, 581-          Data (bus) lines, 85-86
 architecture, 1-15                              584, 594                          Data processing instruction
 components, 14-15                         inputs, 581-538                              addressing, ARM, 411
 data, 11-13                               Intel 8085 processor, 575-581           Data registers, 436
 design, 38-44                             internal processor organization,        Data transfer, 93-94, 100-102, 362,
 evolution of, 16-38, 44-50                      574-575                                364-365
 function, 10-13                           logic, 583-584                           bus interconnection, 93-94
 instructions, 18                          microinstructions, 587-590, 596-624      operations (opcode), 362, 364-365
 integrated circuits, 28-34                micro-operations (micro-ops),            peripheral component
 Intel x86 system, 2, 44-46                      563-569                                   interconnection (PCI),
 introduction to, 8-15                     microprogrammed, 481, 559-560,                  100-102
 microprocessors, 36-38                          586-626                           Database scaling, 691-693
 organization, 1-15                        operation, 559, 561-585                 Decode instruction unit, Cortex-A8
 performance, 38-57                        processor control, 15, 569-581               processor, 547-548
 reader’s and instructor’s guide, 2-6      sequencing, 570, 596-602                Decoder, 592
 reasons for study of, 3-4                Controllers, 90-91, 232-234, 239-242,    Delayed branch, pipelining, 459,
 semiconductors, 34-36                         224                                      501-503
 structure, 10, 13-15                      bus arbiter, 90-91                      Delayed load, pipelining, 503
 transistors, 25-28                        channels and, 243                       Demand paging, 283-284
 USENET newsgroups, 5-6                    input/output (I/O), 232-234,            Denormalized numbers, IEEE
 vacuum tubes, 17-25                             239-242, 224                           standards, 342
 Web site resources, 4-5                   Intel 8237A DMA, 239-242                Device communication, I/O
Condition codes, 370-371, 378,             Intel 82C59A interrupt, 232-234              modules, 223
    383-384, 436-437                      Conversion operations (opcode),          Digital Equipment Corporation
 Advanced RISC Machine (ARM),                  363, 368-369                             (DEC), PDP series computers,
      383-384                             Core, magnetization and, 36                   26, 33-35, 416-419
 branch instructions and, 370-371         Cortex-A8 processor, 544-552             Digital versatile disk (DVD), 205,
 Intel x86 system, 378                     architecture, 544-546                        208-210
 registers for, 436-437                    decode instruction unit, 547-548        Dijkstra’s algorithm, 394-395
Conditional branch instructions,           fetch instruction unit, 546-547         Direct access, 113
    23-24, 370-371, 447-448                floating-point pipeline, 551-552        Direct addressing mode, 402-404
Constant angular velocity (CAV),           instruction-level parallelism and,      Direct mapping, 125-129
    187, 206                                     544-552                           Direct memory access (DMA), 84,
Constant linear velocity (CLV), 207        integer execute unit, 548-551                218, 236-242
Continuous-field simulation, 664           single-instruction multiple-data         configurations, 237-239
Control, 221-222, 364, 369-374, 588-             (SIMD) instructions, 551-552       cycle stealing, 236-237
    590, 592-596, 619-620                  superscalar design, 544-552              direct memory access (DMA), 84,
 branch instructions, 370-371             Current program status registers                 218, 236-242
 I/O modules, 222                              (CPSR), ARM, 472-474                 function, 218, 236-239
 logic, 221                               Cycle master, 250                         Intel 8237A controller, 239-242
 memory, 589-590                          Cycle stealing, 236-237                   interconnection structure and, 84
 microinstructions, 588-590, 595-596      Cycle time, pipelining, 450               registers, 240-242
 operations (opcode), 364, 369-374        Cycles per instruction (CPI), 51-53      Directory protocols, 641-642
 procedure call instructions, 371-374     Cylinders, magnetic disks, 190           Dirty (use) bit, 137
 skip instructions, 371                                                            Discrete components, 28-29
 stack implementation, 373-374            Daisy chain technique, I/O, 232          Disk cache memory, 151
 system operations, 364, 369              Data, 11-13, 22, 24, 28, 220, 352-353,   Disk drive, I/O, 221
 TI 8800 SBD microsequencer                   356-361                              Disks, see Magnetic disks; Optical
      fields, 619-620                     ARM types, 360-361                            memory systems
 transfer of, 364, 369-374                 channels, 28                            Dispatcher, 272
 Wilkes microprogrammed control,           control, 13                             Displacement addressing mode,
      592-596                              input/output (I/O), 220                      402-403, 405-407
 word, 588                                 Intel x86 types, 358-360                Distributed interrupt controller
Control address register (CAR), 598        machine instruction types,                   (DIC), 699-701
Control registers, 435, 437-439,                 352-353, 356-361                  Division, 324-327, 337-340
    464-466                                movement of, 12-13                       floating-point numbers, 337-340
Control hazards, pipelining, 454           operands, 356-358                        partial remainder, 324-325
Control lines, 86                          processing, 11                           twos complement restoring
Control signals, 220, 570-574, 577-578     storage, 11-12                                  algorithm, 325-327
 control unit (CU), 570-574                transfer instructions, 22, 24           Double-data-rate DRAM (DDR
 input/output (I/O), 220                   Data buffering, I/O modules, 223             DRAM), 178-179
 Intel 8085 processor, 575-581            Data exchanges, 84-85                    Double-sided disk, 189
```


## PDF page 873

```text
766     INDEX

Drive, Pentium 4 processor, 540, 542    superscalar programs, 536-537             Frames, I/O memory, 281-282
Dual redundancy disk performance        taxonomy of, 602-606                      Front end, Pentium 4 processor,
    (RAID level 6), 196-198, 23        Exponent value, 328, 334                        539-542
Dynamic random-access memory           External memory, 64, 184-216               Fully nested interrupt mode, 233
    (DRAM), 39, 160-162, 164-166,       direct-access devices, 212                Functional encoding, 607
    173-179                             magnetic disks, 185-194                   Functions, 10-13, 22-23, 28, 65-83,
 cache (CDRAM), 179                     magnetic tape, 210-212                         104-108, 222-233, 242-243
 chip logic, 164-166                    optical systems, 203-210                    components and, 28, 65-83
 double-data-rate (DDR DRAM),           Redundant Array of Independent              computer operation and, 10-13
       178-179                               Disks (RAID), 185, 194-205             execute cycle, 22, 69-74
 high-performance processors,           sequential-access devices, 212              fetch cycle, 21, 69-74
       173-179                                                                      hardwired programs, 67
 internal main memory, 160-162         Failure management, clusters, 656            I/O channels, 243-244
 Rambus (RDRAM), 177                   Fairness arbitration intervals, 248          I/O modules, 83-84, 222-223,
 synchronous (SDRAM), 174-177          Family concept, 481                               242-243
                                       Fetch cycle, 21, 69-74, 440, 443,            IAS computer operation, 21-24
EFLAGS register, Intel x86                   564-566                                input/output (I/O), 83-84, 222-223,
     processors, 462-464                 computer instructions, 21, 69-74                242-243
Electrically erasable programmable       micro-operations (micro-ops),              instruction cycle, 21-24, 69-74, 76-83
     read-only memory                          564-566                              interrupts, 74-83
     (EEPROM), 160, 163                  processor instructions, 440, 443           software components, 67-68
Electronic Numerical Integrator and    Fetch instruction unit, Cortex-A8            von Neuman architecture
     Computer (ENIAC), 17-18                 processor, 546-547                          and, 66-68
Embedded systems, 46-48                Fetch overlap, pipelining, 445, 454
Encoding, microinstruction             FireWire serial bus, 246-250               Gaps, magnetic disks, 185
     execution, 606-607                  configurations, 246-248                  General-purpose registers, 436, 472
Endian byte orders, 396-399              cycle master, 250                        Geometric mean, 55
Erasable programmable read-only          link layer, 247-250                      Global history buffer (GHB), 547
     memory (EPROM), 160, 163,           physical layer, 247-248                  Global variable storage,
     166-167                             transaction layer, 274-248                   registers, 490
  chip packaging, 166-167              Firmware, 588                              Gradual underflow, 342
  internal main memory, 160, 163       First-in first-out (FIFO) algorithm, 136   Grant (GNT) signal, PCI, 102-104
Error correction, 169-173              Fixed-head disk, 188-189                   Guard bits, 338-339
  code functions, 169                  Fixed-point notation, see Integers
  Hamming code, 170                    Fixed-size partitions, 278-279             Hamming code, 170
  hard failure, 169                    Flash memory, 160, 163                     Hard disk, 191
  internal memory, 169-173             Floating-point notation, 327-342,          Hard failure, 169
  parity bits, 170                           544, 551-552                         Hardware, 641-642, 685-690
  semiconductor memory, 169-173          addition, 334-337                         cache coherence solutions,
  single error-correcting (SEC)          arithmetic and logic unit (ALU)                 641-642
        code, 173                              data, 327-342                       multicore computers performance,
  soft error, 169                        arithmetic, 334-342                             685-690
  syndrome words, 170-171                biased representation, 328                parallelism increase, 685-687
Error detection, I/O modules, 223        Cortex-A8 processor pipelining,           power consumption, 687-690
Exceptions, interrupts and, 467,               551-552                            Hardware transparency
     474-475                             denormalized numbers, 342                    approach, 137
Execute cycle, 22, 69-74, 440, 443,      division, 337-340                        Hardwired control unit (CU),
     567-568                             exponent value, 328, 334                     581-584, 594
  computer instructions, 22, 69-74       guard bits, 338-339                      Hardwired programs, 67
  micro-operations (micro-ops),          IEEE standards for, 331-333,             Harmonic mean, 54-55
        567-568                                339-342                            Hash functions, 284-285
  processor instruction, 440, 443        infinity interpretation, 341             Heads, magnetic disks, 185-186,
Execution, 51-53, 218, 224-226, 274-     multiplication, 337-340                      188-189
     276, 482-487, 530-533, 536-537,     NaNs, 341                                High-definition optical disks
     543-544, 570, 602-614, 646          normalized numbers, 328-329                  (HD DVD), 210
  control unit (CU), 570, 602-614        overflow, 330, 33                        High-level language (HLL), 152-153,
  encoding, 606-607                      Pentium 4 execution unit, 544                482-487
  I/O techniques, 218, 224-226           precision considerations, 338-340         operands, 485-486
  IBM 3033 processor, 612-614            principles, 327-331                       operations, 484-485
  instruction rate, 51-53                representation, 327-333                   performance characteristics,
  LSI-11 processor, 607-612              rounding, 339-340                               152-153
  microinstructions, 602-614             significand, 328, 334                     procedure calls, 486-487
  multithreading, 646                    subtraction, 334-337                      reduced instruction set computers
  out-of-order, 530-533, 543-544         underflow, 330, 334, 341                        (RISC), 482-487
  process, 274-276, 646                Floppy (contact) magnetic disks,            semantic gap and, 482-484
  RISC machine instructions, 482-487         189, 191                             Host channel adapter (HCA), 251
```


## PDF page 874

```text
                                                                                                        INDEX        767
IAS computer, 18-24                           interconnection structure, 83-84        Intel Pentium 4 processor, 538-544
IBM, see International Business               processor communication,                machine parallelism and, 528-529,
     Machines (IBM)                                 84, 222-223                            534-536
IEEE, see Institute of Electrical and         structure, 223-224                      output dependency, 530-532
     Electronics Engineers (IEEE)           Institute of Electrical and               procedural dependency, 528
Immediate addressing mode, 402-403                Electronics Engineers (IEEE),       register renaming, 533-534, 543
Immediate constants, ARM, 424-425                 3-4, 331-333, 339-342               resource conflict, 528
Indexing, 406-407                             denormalized number                     superscalar processors and, 304,
Indirect addressing mode, 402-404                   standards, 342                         483, 522-557
Indirect instruction cycle, 441, 443, 566     floating-point notation standards,      true data (flow) dependency,
InfiniBand, 250-253                                 331-333, 339-342                       526-528
Infinity, IEEE interpretation, 341            infinity interpretation, 341          Instruction prefetch (fetch overlap),
Infix notation, 393                           Joint Task Force publications, 3-4         445, 454
Input/Output (I/O), 13, 14, 64, 68,           NaN standards, 341                    Instruction register (IR), 21,
     83-84, 199-200, 217-258, 364, 369        rounding approaches, 339-340               70, 438
  address register (I/OAR), 68              Instruction buffer register (IBR), 21   Instruction sets, 52, 303-304, 348-431,
  buffer register (I/OBR), 68               Instruction cycle, 21-24, 69-83,             505-507, 513-515, 674-676
  channels, 224, 243-244                          440-444, 568-569. See also          addressing modes, 304, 400-413
  component functions, 28                         Direct memory access (DMA)          Advanced RISC Machine (ARM),
  computer systems, 64, 68, 217-258           code (ICC), 568-569                          360-361, 381-384, 411-413,
  controllers, 232-234, 239-242, 224          computer functions, 69-83                    424-426
  data movement and, 14                       data flow, 441-444                      architecture, 52
  direct memory access (DMA), 84,             execute cycle, 22, 69-74, 440, 443      assembly language, 426-428
        218, 236-242                          fetch cycle, 21, 69-74, 440, 443        central processing unit (CPU)
  disk drive, 221                             IAS computer, 21-24                          functions, 303-304, 348-431
  execution techniques, 218, 224-226          indirect cycle, 441, 443                data types, 358-361
  FireWire serial bus, 246-250                I/O modules, 83                         design, 355-356
  function, 242-243                           interrupt cycle, 76-78, 440, 444        endian byte orders, 396-399
  high data-transfer capacity, 199            interrupts and, 74-83                   IBM 3090 vector facility ALU,
  high request rate, 200                      micro-operations (micro-ops),                674-676
  InfiniBand, 250-253                               568-569                           instruction formats, 304, 413-428
  Intel 82C55A programmable                   multiple interrupts, 78-83              Intel x86, 358-360, 374-381, 408-
        peripheral interface, 234-236         processor, 440-444                           410, 421-424
  Intel 82C59A interrupt controller,          state diagrams, 73, 80, 442             machine instructions, 348-390
        232-234                             Instruction execution rate, 51-53         MIPS R4000 microprocessor,
  Intel 8237A DMA controller,               Instruction formats, 304, 413-428,             505-507
        239-242                                   497-498, 507, 515-517               operands, 303, 350-351, 356-358
  interconnection structure, 83-84            Advanced RISC Machine (ARM),            operations (opcode), 303, 350,
  interfaces, 218-219, 234-236,                     424-426                                362-384
        244-253                               assembly language, 426-428              reduced instruction set computers
  interrupt-driven, 218, 228-236              bit allocation, 414-418                      (RISC), 505-507, 513-515
  keyboard/monitor arrangement, 221           Intel x86, 421-424                      Scalable Processor Architecture
  modules, 83-84, 218-219, 222-224,           length, 413-414                              (SPARC), 513-515
        242-243                               MIPS R4000 microprocessor, 507          stacks, 390-395
  multipoint interfaces, 245-246              PDP-8 design, 416-417                 Instruction window, 532
  operations (opcode), 364, 369               PDP-11 design, 418-419                Instructions, see Machine
  peripheral (external) devices,              PDP-10 design, 417-418                     instructions, Micro-operations
        219-221                               reduced instruction set computers     Integers, 307-327, 544, 548-551
  peripheral data devices, 13                       (RISC), 497-498, 507, 515-517     addition, 314-317
  point-to-point interfaces, 245              Scalable Processor Architecture         arithmetic and logic unit (ALU)
  programmed, 218, 224-228,                         (SPARC), 515-517                       data, 307-327
        234-236                               variable-length, 418-421                arithmetic, 312-327
  RAID 0 performance for, 199-200             VAX design, 420-421                     converting between bit lengths,
I/O channels, 224, 243-244                  Instruction-level parallelism, 304,            310-312
I/O modules, 83-84, 218-219, 222-224,             522-557                             Cortex-A8 processor execute unit,
     242-243                                  Advanced RISC Machine (ARM)                  548-551
  computer functions and, 83                        Cortex-A8 processor, 544-552      division, 324-327
  control and timing                          antidependency, 532-533                 fixed-point, 312
        requirements, 222                     branch prediction, 536                  multiplication, 317-324
  data buffering, 223                         degree of instruction execution         negation, 313-314
  device communication, 223                         and, 526-528                      overflow, 314-315
  error detection, 223                        execution of superscalar programs,      Pentium 4 processor execution
  evolution of, 242-243                             536-537                                unit, 544
  function, 83-84, 222-223                    implementation of superscalar           representation, 307-312
  input/output interfaces and,                      programs, 537                     sign magnitude, 308
        218-219                               instruction issue policy, 529-533       subtraction, 314-317
```


## PDF page 875

```text
768     INDEX

Integers (continued)                     superscalar processor design,              register-to-register organization,
  twos complement, 308-310,                    538-544                                    671-647
        312-327                          timing operation, 578-581                  700/7000 series computers, 25-28
  unsigned multiplication, 317-319     Interactive operating system                 360 series computer, 31-33
Integrated circuits, development of,        (OS), 264                               3033 processor microinstructions,
     28-34                             Interconnections, 14-15, 63, 83-108, 639           600-601, 612-614
Intel x86 system, 2, 44-46, 232-236,     bus, 15, 85-94                             3090 vector facility, 670-676
     239-242, 288-293, 358-360,          computer structure and, 14-15, 63          z990 SMP mainframes, 637-640
     374-381, 408-410, 421-424,          data exchanges, 84-85                    International Reference Alphabet
     439-440, 460-469, 538-544,          I/O modules, 83-84                            (IRA), 221
     575-581, 651, 696-699               memory modules, 83                       Interrecord gaps, 211
  addressing mode, 408-410               peripheral component (PCI), 95-104       Interrupt cycle, 74-83, 80, 440, 444,
  cache memory, 140-143                  processor signals, 84                         566-567
  call/return instructions, 377          switched, SMP, 639                         computer instructions, 76-78, 80
  chip multiprocessing, 651            Interfaces, 218-219, 234-236, 244-253        micro-operations (micro-ops),
  condition codes, 378                   external I/O, 244-253                            566-567
  control register, 464-466              FireWire serial bus, 246-250               processor instructions, 440, 444
  Core Duo, 696-698                      InfiniBand, 250-253                      Interrupt-driven I/O, 218, 224-226,
  Core i7, 698-699                       input/output (I/O), 218-219,                  228-236
  CPU instruction sets, 358-360,               234-236, 244-253                     bus arbitration technique, 232
        374-381, 408-410, 421-424        I/O modules, 218-219                       daisy chain technique, 232
  data types, 358-360                    Intel 82C55A programmable                  design and implementation of,
  direct memory access (DMA) and,              peripheral, 234-236                        230-232
        239-242                          multipoint, 245-246                        drawbacks of, 236
  EFLAGS register, 462-464               parallel I/O, 244-245                      execution, 218, 224-226
  82C55A programmable peripheral         point-to-point, 245                        Intel 82C55A programmable
        interface, 234-236               serial I/O, 244-245                              peripheral interface, 234-236
  82C59A interrupt controller,         Interleaved memory, 168                      Intel 82C59A interrupt controller,
        232-234                        Interleaved multithreading, 647-650                232-234
  8237A DMA controller, 239-242        Intermediate queues, 277-278                 multiple interrupt lines, 231
  8085 processor control unit (CU),    Internal memory, 64, 158-183                 interrupt processing, 228-230
        575-581                          chips, 164-168                             programmed I/O and, 224-226,
  8086 microprocessor registers,         dynamic random-access memory                     234-236
        439-440                                (DRAM), 160-162, 164-166,            software poll technique, 232
  80486 information pipelining,                173-179                            Interrupt service routine (ISR), 82-83
        460-461                          electrically erasable programmable       Interrupts, 74-83, 228-232, 233-234,
  80386 microprocessor registers,              read-only memory                        267, 275, 467-469, 474-475, 697,
        439-440                                (EEPROM), 160, 163                      699-703
  evolution of, 44-46                    erasable programmable read-only            advanced programmable interrupt
  external signals, 577-578                    memory (EPROM), 160, 163,                  controller (APIC), 697
  I/O memory management,                       166-167                              Advanced RISC Machine (ARM)
        288-293                          error correction, 169-173                        processing, 474-475
  instruction format, 421-424            flash memory, 160, 163                     ARM11 MPCore, 699-703
  instruction-level parallelism and,     high-level performance, 173-179            disabled, 79
        538-544                          interleaved, 168                           distributed interrupt controller
  interrupt-driven I/O and, 232-236      main (cell), 159-168                             (DIC), 699-701
  interrupt processing, 467-469          programmable read-only memory              exceptions and, 467, 474-475
  machine instructions, 358-360,               (PROM), 160, 163                     fully nested mode, 233
        374-381                          random-access memory (RAM),                handling, 77, 469, 700-703
  memory management                            160-161                              instruction cycle and, 74-83
        instructions, 377                read-only memory (ROM), 160,               Intel 82C59A modes, 232-234
  MMX (mutimedia task)                         162-163                              Intel x86 processing, 467-469, 697
        instructions, 378-381            semiconductors, 159-183                    multicore computers, 697, 699-703
  MMX registers, 466-467                 static random-access memory                multiple, 78-83, 230-232
  multicore computer organization,             (SRAM), 162                          operating system (OS)
        696-699                        International Business Machines                    hardware, 267
  operations (opcode), 374-381              (IBM), 25-28, 31-33, 600-601,           processing, 228-230
  Pentium 4 processor, 140-143,             612-614, 637-640, 651-653,              program flow of control and, 74-76
        538-544, 651                        670-676                                 request signal, 76
  Pentium II processor, 288-293          address generation sequencing,             rotating mode, 234
  processor organization, 461-469              600-601                              scheduling process, 275
  programmable I/O and, 234-236          ALU instruction set, 674-676               special mask mode, 234
  register organization, 461-467         compound instruction                       vector tables, 467-468, 474
  single-instruction multiple-data             execution, 674                       vectored, 232
        (SIMD) instructions, 378-381     Power5 chip multiprocessing,             Isochronous data transmission, 248-249
  status flags, 378                            651-653                            Isolated I/O, 227
```


## PDF page 876

```text
                                                                                                   INDEX      769
Job, operating system (OS), 264          reduced instruction set computers       parameters, 292, 297
Job control language (JCL), 266                (RISC), 482-487, 496              partitioning, 278-281
                                         RISC execution, 482-487                 segmentation, 287-288, 289-291
Kernel (nucleus), 263                    symbolic representation, 351-352        swapping, 277-278
Keyboard arrangement, I/O, 221           test, 353                               translation lookaside buffer
                                        Machine parallelism, 528-529, 534-536          (TLB), 285-287, 293-294
Lands, compact disks, 206               Magnetic disks, 185-194                  virtual memory, 283-285, 294-295
Large-scale integration (LSI), 34        constant angular velocity (CAV),       Memory management unit (MMU),
Last-in-first-out (LIFO) queue,                187-188                              122-123, 294-295
     390-392, 407                        cylinders, 190                         Memory-mapped I/O, 227
Leading edge, 108-109                    data formatting, 186-188               Memory modules, 83
Least-frequently used (LFU)              floppy (contact), 189, 191             Memory protection, OS, 267
     algorithm, 136                      heads, 185-186, 188-189                Memory systems, 110-216
Least-recently used (LRU)                multiple platters, 190                  access, 113, 116
     algorithm, 136, 283                 multiple zone recording, 188            addressable units, 112
Linear tape-open (LTO) system, 212       parameters, 191-194                     cache, 110-157
Lines, cache memory, 119-110, 138        read mechanisms, 185-186                capacity, 112
Link layer, 247-250, 253                 rotational delay (latency), 192-193     external, 184-216
Links, InfiniBand, 251                   rotational positional sensing           hierarchy, 114-118
Little endian ordering, 396-399                (RPS), 192                        hit, 116
Load balancing, clusters, 656            seek time, 192-193                      internal, 158-183
Load/store addressing, ARM, 411          sequential organization, 193-194        locality of reference, 117, 151-153
Load/store multiple addressing,          single and double sides, 189            location, 111-112
     ARM, 412-413                        tracks, 185, 190-191                    miss, 116
Locality of reference, 117, 151-153      transfer time, 192-193                  organization, 114
Logic (Boolean) instructions, 353        Winchester format, 189, 191             performance, 113-114, 116, 151-157
Logic-memory performance                 write mechanisms, 185-186               physical characteristics of, 114
     balance, 40-42                     Magnetic tape, 210-212                   secondary (auxiliary), 117
Logical address, 281, 282               Magnetoresistive sensor, 186             two-level, 151-157
Logical data operands, 358              Main memory, 14, 68, 122-123, 151,       unit of transfer, 112-113
Logical operations (opcode), 363,           159-161, 262-264                     word, 112
     366-368                             cache (physical), 122-123, 151         MESI (modified, exclusive, shared,
Logical shift, 366-367                   computer component of, 14, 68              or invalid) protocol, 642-645
Long-term scheduling, 271-272            internal (cell), 159-168               Microelectronics, development of,
Loop buffer, pipelining, 454-455         kernel (nucleus), 263                      29-31
Loop unrolling, pipelining, 503-504      OS resource management, 262-264        Microinstruction bus (MIB), 609-610
LSI-11 processor, 601-602, 607-612      Mantissa, 328                           Microinstructions, 587-590, 596-624
  control unit (CU) organization,       Mapping functions, 124-135               control memory, 589-590
        609-611                          associative, 129-131                    encoding, 606-607
  execution, 607-612                     cache memory, 124-135                   execution, 602-614
  microinstruction format, 611-612       direct, 125-129                         formats, 611-612, 615-617
  microinstructions, 601-602, 607-612    set-associative, 131-135                horizontal, 589, 605-606
  sequencing, 601-602                   Medium-term scheduling, 272              IBM 3033 processor, 600-601,
                                        Memory address register (MAR),                 612-614
Machine cycles, 578-581                     21, 68, 72, 438                      LSI-11 processor, 601-602, 607-612
Machine instructions, 348-390,          Memory bank, 168                         sequencing, 596-602, 617-620
    482-487, 496                        Memory buffer register (MBR), 21,        taxonomy of, 602-606
 addresses, 353-355                         68, 72, 438                          TI 8800 Software Development
 Advanced RISC Machine (ARM),           Memory cycle time, 26-28, 113                  Board (SBD), 614-624
      360-361, 381-384                  Memory instructions, 353                 vertical, 592, 605-606
 arithmetic, 353                        Memory management, 260, 270,             Wilkes control, 595-596
 branch, 353, 370-371                       277-298, 377                        Micro-operations (micro-ops),
 data types, 352-353, 356-361            access control, 298                        538-540, 543-544, 563-569
 elements of, 350-351                    addresses, 280-281, 288-289, 294-295    allocation, 543
 high-level languages (HLL) and,         Advanced RISC Machine (ARM),            control unit (CU), 563-569
      482-487                                  293-298                           execute cycle, 567-568
 instruction set design, 355-356         compaction, 280                         fetch cycle, 564-566
 Intel x86, 358-360, 374-381             formats, 290, 295-298                   front end generation of, 539-540
 logic (Boolean), 353                    input/output (I/O), 260, 270,           indirect cycle, 566
 memory, 353                                   277-298                           instruction cycle, 568-569
 operands, 350-351, 356-358,             Intel Pentium II processor, 288-293     interrupt cycle, 566-567
      485-486                            Intel x86 machine instructions, 377     Pentium 4 processor, 538-540,
 operations (opcode), 350, 362-384,      multiprogramming and, 270, 277                543-544
      484-485                            operating systems (OS), 260, 270,       queuing, 544
 procedure calls, 371-374, 377,                277-298                           scheduling and dispatching, 544
      486-487                            paging, 281-285, 291-293                superscalar processors, 538-540
```


## PDF page 877

```text
770     INDEX

Microprocessors, 36-38, 39-40, 439-440   Multiple instruction, multiple data       machine instructions, 350-351
 development of, 36-38                       (MIMD) stream, 630-632                numbers, 356-357
 Intel 80386 registers, 439-440          Multiple instruction, single data         packed decimal representation,
 Intel 8086 registers, 439-440               (MISD) stream, 630-632                      357-358
 Motorola MC68000 registers,             Multiple interrupt lines, I/O, 231        reduced instruction set computers
       439-440                           Multiple parallel processing, 669-670           (RISC), 485-486
 register organizations, 439-440         Multiple platters, magnetic disks, 190   Operating system (OS), 64, 259-302
 speed (performance of), 39-40           Multiple streams, pipelining, 454         Advanced RISC Machine (ARM)
Microprogrammed control units,           Multiple zone recording, 188                    memory management,
     481, 559-560, 586-626               Multiplexor, 28                                 293-298
 advantages and disadvantages of,        Multiplexor channel, 243-244              batch, 264, 265-270
       594, 496                          Multiplication, 317-324, 337-340          computer system support, 64,
 control memory, 589-590                  Booth’s algorithm, 322-324                     259-302
 decoder, 592                             floating-point numbers, 337-340          evolution of, 264-265
 development of, 587                      twos complement, 319-324                 functions, 260-271
 execution, 602-614                       unsigned integers, 317-319               Intel Pentium II memory
 firmware, 588                           Multiplier quotient (MQ), 21                    management, 288-293
 IBM 3033 processor, 612614              Multipoint interfaces, 245-246            interactive, 264
 LSI-11 processor, 601-602, 607-612      Multiprocessor OS design, SMP             interrupts, 267
 microarchitecture, 590-592                  considerations for, 636-637           memory management, 260, 270,
 microinstructions, 587-590, 596-624     Multiprogramming operating system               277-298
 sequencing, 596-602                         (OS), 264, 267-270, 277               memory protection, 267
 TI 8800 Software Development             batches, 267-270                         multiprogramming, 264, 267-270
       Board (SBD), 614-624               memory management and, 270, 277          objectives, 260-261
 Wilkes control, 592-596                  uniprogramming compared to,              privileged instructions, 267
Microprogramming language, 588                  264, 270                           resource management, 262-264,
Migratory lines, 703-704                 Multitasking, operating systems                 269-270
Millions of floating-point operations        (OS), 268                             scheduling, 260, 264, 271-277
     per second (MFLOPS) rate,           Multithreading, 629, 646-653              setup time, 264-265
     52-53                                chip multiprocessing, 629, 651-653       time-sharing, 267, 270-271
Millions of instructions per second       explicit, 647-651                        uniprogramming, 264, 27
     (MIPS) rate, 52-53                   implicit, 646-647                        user/computer interfacing, 261-262
MIPS R4000 microprocessor,                parallel processing, 629, 646-653        utilities, 261-262
     504-511                              process, 646-647                        Operations (opcode), 20, 24, 303,
 instruction format, 507                  switches, 647                               350, 362-384, 484-485
 instruction set, 505-507                 thread, 647                              Advanced RISC Machine (ARM),
 pipelining instructions, 507-511                                                        381-384
Mirrored disk performance (RAID          NaNs, IEEE standards, 341                 arithmetic, 362, 365-366
     level 1), 196-197, 200-201          Negation, integers, 313-314               computer instructions, 20, 24
MMX (mutimedia task), Intel x86          Network layer, 253                        conversion, 363, 368-369
     processors, 387-381, 466-467        Noncacheable memory approach, 137         data transfer, 362, 364-365
 instructions, 378-381                   Nonredundant disk performance             high-level language (HLL), 484-485
 registers, 466-467                          (RAID level 0), 196-200               input/output (I/O), 364, 369
Mnemonics, 351                           Nonremovable disk, 189                    Intel x86, 374-381
Monitor (simple batch OS), 265-267       Nonuniform memory access                  logical, 363, 366-368
Monitor arrangement, I/O, 221                (NUMA), 627, 629-631, 660-663         machine instructions, 350, 362-384
Moore’s law, 30-31                        advantages and disadvantages             reduced instruction set computers
Motorola MC68000 microprocessor                 of, 663                                  (RISC), 484-485
     registers, 439-440                   cache-coherent (CC-NUMA),                system control, 364, 369
Movable-head disk, 189                          660-663                            transfer of control, 364, 369-374
Multicore computers, 627, 684-706         motivation, 660-661                     Optical memory systems, 203-210
 ARM11 MPCore, 699-704                    organizations, 661-663                   Blu-ray DVD, 205, 210
 chip multiprocessors as, 685             parallel processor architecture,         compact disk (CD), 203, 205-209
 database scaling, 691-693                      629-631                            digital versatile disk (DVD), 205,
 hardware performance, 685-690            uniform memory access                          208-210
 Intel Core Duo, 696-698                        (UMA), 660                         high-definition optical disks (HD
 Intel Core i7, 698-699                  Normalized numbers, 328-329                     DVD), 210
 Intel x86 organization, 696-699         Numerical data operands,356-357           types of, 205
 organization, 694-696                                                            Original equipment manufacturers
 parallelism increase, 685-687           Offset addressing, ARM, 411                  (OEM), 34
 power consumption, 687-690              Opcode, see Operations (opcode)          Orthogonality, 418
 software performance, 690-694           Operands, 303, 350-351, 356-358,         Out-of-order execution, 530-533,
 speedup time increase, 690-691              485-486                                  543-544
 threading, 693-694                       characters, 357-358                     Output dependency, parallelism,
Multicore processors, 44                  high-level language (HLL), 485-486          530-532
Multilevel cache memory, 138-138          logical data, 358                       Overflow, 314-315, 330, 334
```


## PDF page 878

```text
                                                                                                    INDEX       771
Packed decimal representation,           micro-operations (micro-ops),            speedup factor, 450-451
     357-358                                  538-540, 543-544                    strategy, 444-449
Page fault, 283                          organization, 140-143                    superpipelined approach, 525-526
Page tables, 282, 284-285, 294-295       out-of-order execution logic,            superscalar approach compared
Pages, I/O memory, 281-282                    543-544                                   to, 525-526
Paging, 281-285, 291-293                 register renaming, 543                   vector computations and, 666-669
  demand, 283-284                        superscalar design, 538-544            Pits, compact disks, 206
  frame allocation, 281-282              trace cache fetch, 540, 542            Platters, 185, 189-190
  I/O memory management,                 trace cache net instruction pointer,   Point-to-point interfaces, 245
        281-285, 291-293                      540-542                           Pollack’s rule, 690
  page replacement, 283-284            Pentium II processor, 288-293            POP stack operation, 391
  page tables, 282, 284-285              address spaces, 288-289                Postfix notation, 393-394
  Pentium II processor, 291-293          formats for memory                     Postindexing, 407, 411
  virtual memory, 283-285                     management, 290                   Power consumption, 687-690
Parallel I/O interfaces, 244-245         I/O memory management, 288-293         Power density, 42-43
Parallel organization, 627-706           paging, 291-293                        Power management logic, 697-698
  cache coherence, 629, 640-645          parameters for memory                  Preindexing, 407, 411
  chip multiprocessing, 629, 648-653          management, 292                   Privileged instructions, 267
  clusters, 629, 653-660                 segmentation, 289-291                  Procedural dependency,
  multicore computers, 627, 684-706      virtual address fields, 291                  parallelism, 528
  multiple processor organizations,    Peripheral component                     Procedure calls, 371-374, 377, 486-487
        630-631                             interconnection (PCI), 95-104         control transfer instructions,
  multithreading, 629, 646-653           arbitration, 102-104                           371-374
  nonuniform memory access               bus interconnection structure, 95-98     high-level language (HLL),
        (NUMA), 627, 629-631,            commands, 99-100                               486-487
        660-663                          configuration, 95-96                     Intel x86 call/return
  parallel processing, 627-683           data transfers, 100-102                        instructions, 377
  symmetric multiprocessors (SMP),       grant (GNT) signal, 102-104              reduced instruction set computers
        627, 629-640, 659-660            request (REQ) signal, 102-104                  (RISC), 486-487
  vector computation, 664-676            signal lines, 97-98                      stack implementation of, 373-374
Parallel recording, 211                  special interest group (SIG), 95       Process, 271-276, 646-647
Parallelism, 304, 522-557, 656,        Peripheral (external) devices, I/O,        concept of, 271
     685-687                                219-221                               control block, 273-274
  cluster applications, 656            Phase change, 208                          execution, 274-276, 646
  instruction issue policy, 529-533    Physical address, 281, 282                 interrupt, 275
  instruction-level, 304, 522-557      Physical dedication, 90                    multithreading, 646-647
  limitations, 526-528, 530-533        Physical layer, 247-248, 253               resource ownership, 646
  machine, 528-529, 534-536            Pipelining, 444-461, 481, 500-504,         scheduling, 271-276, 646
  multicore computer increase,              507-511, 525-526, 551-552,            states, 272-274
        685-687                             666-669                               switch, 647
Parameters, magnetic disks, 191-194      branch prediction, 455-459             Processors, 14-15, 84, 222-223, 304,
Parametric computing, 657                branches and, 454-459                        423-479
Parity bits, 170                         bubble, 451                              Advanced RISC Machine (ARM)
Partial remainder, 324-325               Cortex-A8 processor, 551-552                   organization, 469-475
Partitioning, I/O memory                 cycle time, 450                          arithmetic and logic unit (ALU),
     management, 278-281                 delayed branch, 459, 501-503                   15, 434-435
Passive standby clustering method,       delayed load, 503                        communication, 84, 222-223
     654-655                             development of, 481                      control signals, 570-574, 577-578
PCI, see Peripheral component            floating-point instructions,             control unit (CU), 15, 569-581
     interconnection (PCI)                    551-552, 667-669                    functional requirements, 569-570
PDP-8 instruction format design,         hazards, 451-454                         I/O modules, 84, 222-223
     416-417                             instruction prefetch (fetch              instruction cycle, 440-444
PDP-11 instruction format design,             overlap), 445, 454                  Intel 8085, 575-581
     418-419                             Intel 80486 processor, 460-461           Intel x86 organization, 461-469
PDP-10 instruction format design,        loop buffer, 454-455                     internal organization, 574-575
     417-418                             loop unrolling, 503-504                  interrupt processing, 467-469,
Pentium 4 processor, 140-143,            MIPS R4000 microprocessor,                     474-475
     538-544, 651                             507-511                             modes, ARM, 471-472
  allocation, 543                        multiple streams, 454                    pipelining instructions, 444-461
  chip multiprocessing, 651              optimization, 501-504                    registers, 15, 434-440, 461-467,
  drive, 540, 542                        performance, 450-451                           472-474
  floating-point execution unit, 544     processor instructions, 444-461          requirements of, 433-435
  front end, 539-542                     RISC instructions, 500-504,              signals, 84
  instruction-level parallelism and,          507-511                             structure and function, 304, 432-479
        538-544                          single-instruction multiple-data         system interconnection (bus),
  integer execution unit, 544                 (SIMD) instructions, 551-552              14-15, 84, 434-435
```


## PDF page 879

```text
772     INDEX

Program counter (PC), 21, 69-70, 438    MIPS R4000 microprocessor,               memory address (MAR), 21, 438
Program status word (PSW), 438                504-511                            memory buffer (MBR), 21, 438
Programmable read-only memory           operands, 485-486                        microprocessor organizations,
     (PROM), 160, 163                   operations, 484-485                            439-440
Programmed I/O, 218, 224-228,           pipelining instructions, 500- 504,       MMX, 466-467
     234-236                                  507-511                            Motorola MC68000
  commands, 225-226                     procedure calls, 486-487                       microprocessor, 439-440
  drawbacks of, 236                     register-to-register characteristics,    program counter (PC), 21, 438
  execution, 218, 224-226                     496-497                            program status word (PSW), 438
  instructions, 226-228                 registers, 487-494, 511-513              reduced instruction set computers
  Intel 82C55A programmable             Scalable Processor Architecture                (RISC), 487-494, 511-513
       peripheral interface, 234-236          (SPARC), 511-517                   registers, 15, 434-440
  interrupt-driven I/O and, 224-226,   Redundant Array of Independent            Scalable Processor Architecture
       234-236                             Disks (RAID), 185, 194-205                  (SPARC), 511-513
  isolated, 227                         bit-interleaved parity (level 3),        status, 435, 437-439
  memory-mapped, 227                          196-198, 201-202                   TI 8800 SBD microsequencer, 619
PUSH stack operation, 391               block-level distributed parity           user-visible, 435-437
                                              (level 5), 196-198, 203            windows, 488-490, 511-513
Queues, 276-278, 544                    block-level parity (level 4),           Relative address, 282, 406
 I/O, 276-277                                 196-198, 202-203                  Removable disk, 189
 intermediate, 277-278                  characteristics of, 194-197             Replacement algorithms, cache
 long- and short-term, 276              dual redundancy (level 6), 196-             memory, 136
 memory management swapping,                  198, 23                           Request (REQ) signal, PCI, 102-104
       277-278                          Hamming code, redundant via             Resident monitor, 265
 micro-operations (micro-ops), 544            (level 2), 196-197, 201           Residual control, 601
 processor scheduling, 276-277          levels, 195-197, 204-205                Resistive-capacitive (RC) delay, 43
Quick Path Interconnect (QPI), 699      mirrored (level 1), 196-197, 200-201    Resource conflict, parallelism, 528
Quiet NaN, 341                          nonredundant (level 0), 196-200         Resource encoding, 607
                                        redundancy, 3, 201-202                  Resource hazards, pipelining, 451-452
Radix point, 307                        striping (level 0), 196-200             Resource management, OS, 262-264,
RAID, see Redundant Array of           Redundant disk performance via               269-270
    Independent Disks (RAID)               Hamming code (RAID level 2),         Resource ownership process, 646
Rambus DRAM (RDRAM), 177                   196-197, 201                         Reverse Polish notation, 393-394
Random access, 113                     Register renaming, 533-534, 543          RISC, see Reduced instruction set
Random-access memory (RAM),            Register-to-register organization,           computers (RISC)
    160-161                                496-497, 671-647                     Rotate (cyclic shift) operation, 368
Rate metric measures, 55-56            Registers, 15, 20-21, 402-405, 434-      Rotating interrupt mode, 234
Read hit/miss, 644                         440, 461-467, 472-474, 487-494,      Rotational delay (latency), magnetic
Read mechanisms, magnetic disks,           511-513, 619, 671-674                    disks, 192-193
    185-186                             address, 436                            Rotational positional sensing
Real memory, 284                        addressing mode, 402-405                    (RPS), 192
Read-only memory (ROM), 160,            Advanced RISC Machine (ARM)             Rounding, IEEE standards, 339-340
    162-163                                   organization, 472-474             Router, InfiniBand, 251
Read-with-intent-to-modify              cache memory compared to,
    (RWITM), 644-645                          490-492                           Saturation arithmetic, 387
Reduced instruction set computers       compiler-based optimization,            Scalable Processor Architecture
    (RISC), 2, 304, 480-521                   492-494                                (SPARC), 511-517
 addressing mode simplicity,            condition codes (flags), 436-437          instruction format, 515-517
      496-497                           control, 435, 437-439, 464-466            instruction set, 513-515
 architecture, 494-500                  current program status (CPSR),            register set, 511-513
 CISC and superscalar systems                 472-474                           Scheduling, 260, 264-265, 271-277,
      compared to, 483                  data, 436                                    544, 646
 compiler-based register                EFLAGS, 462-464                           efficiency of, 264-265
      optimization, 492-494             general-purpose, 436, 472                 interrupt process, 275
 complex instruction set computer       global variable storage, 490              long-term, 271-272
      (CISC) architecture               IAS computer memory and, 20-21            medium-term, 272
      compared to, 498-500, 517-        IBM 3090 vector facility, 671-674         micro-operations (micro-ops), 544
      518                               indirect addressing mode,                 multithreading, 646
 development of, 482                          402-403, 405                        operating system (OS) function,
 high-level language (HLL) and,         instruction (IR), 21, 438                       260, 264, 271-277
      482-487                           instruction buffer (IBR), 21, 438         process, 271-274, 646
 instruction execution, 482-487         Intel 80386 microprocessor,               queues, 276-277
 instruction formats, 497-498, 507,           439-440                             short-term, 272-277
      515-517                           Intel 8086 microprocessor, 439-440        state of a process, 272-274
 instruction sets, 505-507, 513-515     Intel x86 organization, 461-467           techniques, 274-277
 machine cycle instructions, 496        larger file approaches, 487-492         Secondary (auxiliary) memory, 117
```


## PDF page 880

```text
                                                                                                    INDEX       773
Sectors, magnetic disks, 185             development of, 26                        register renaming, 533-534
Seek time, magnetic disks, 192-193       multicore computer performance,           superpipelined approach
Segmentation, Pentium II processor,            690-694                                  compared to, 525-526
     287-291                             system components, 67-68                Swapping, I/O memory
Selector channel, 243-244                Valve game threading, 693-694                management, 277-278
Semantic gap, 482-484                  Software Development Board                Switch, 251, 647
Semiconductors, 34-36, 159-183. See          (SBD), 614-624                      Symmetric multiprocessors (SMP),
     also Internal memory              Software poll technique, I/O, 232              627, 629-640, 659-660
Sequencing, 570, 596-602, 617-620      Solid-state devices, 25                     clusters compared to, 659-660
  address generation, 600-601          Spatial locality, 153                       IBM z990 mainframes, 637-640
  branch control logic techniques,     Special interest group (SIG), PCI, 95       mainframe, 637-640
        597-600                        Special mask interrupt mode, 234            multiprocessor OS design
  control unit (CU), 570, 596-602      Speed metric measures, 55                        considerations, 636-637
  design considerations, 596-597       Speedup factor, 450-451, 690-691            organization, 634-636
  IBM 3033 processor, 600-601          Split cache memory, 140                     parallel processor architecture,
  LSI-11 processor, 601-602            Stacks, 354, 373-374, 390-395, 402-              629-631
  microinstructions, 596-602                 403, 407-408, 619                     switched interconnections, 639
  TI 8800 SDB microsequencer,            addressing mode, 402-403, 407-408         system characteristics, 632-634
        617-620                          central processing unit (CPU)             two-level shared caches, 639-640
Sequential access, 113                         instructions, 354, 390-395        Synchronous DRAM (SDRAM),
Sequential organization, magnetic        expression evaluation, 393-395               174-177
     disks, 193-194                      frames, 374                             Synchronous timing, 91-92
Serial I/O interfaces, 244-245           operations, 390-391                     Syndrome words, 170-171
Serial recording, 211                    pointer (SP), 392                       System control element (SCE),
Serpentine recording, 211-212            procedure call implementation,               638-639
Server clustering approaches, 622              373-374                           System control operations, 364, 369
Set-associative mapping, 131-135         processor implementation, 391-393       System interconnection (bus), 14-15,
Setup time, operating system (OS)        TI 8800 SBD microsequencer, 619              84, 434-435
     efficiency, 264-265                 zero-address instructions, 354          System Performance Evaluation
Short-term scheduling, 272-277         State diagrams, instruction cycles, 73,        Corporation (SPEC), 54-56
Sign-magnitude representation, 308           80, 442
Signal lines, PCI, 97-98               State of a process, 272-274               Tags, cache memory, 120
Signaling NaN, 341                     Static random-access memory               Target channel adapter (TCA), 251
Significand, 328, 334                        (SRAM), 162                         Temporal locality, 153
Simultaneous multithreading            Status flags, 378                         Test instructions, 353
     (SMT), 648-651                    Status registers, 435, 437-439            Texas Instruments, see TI 8800
Single error-correcting (SEC)          Status signals, I/O, 220                       Software Development Board
     code, 173                         Stored-program concept, 18                     (SBD)
Single-instruction multiple-data       Striped disk performance (RAID            Thermal control units, 696-697
     (SIMD), 378-381, 551-552,               level 0), 196-200                   Thrashing, 128, 283
     630-632                           Subactions, FireWire, 249                 Thread, 647
  Intel x86 instructions, 378-381      Subnets, InfiniBand, 251                  Threading, multicore computers,
  pipelining instructions, 551-552     Subtraction, 314-317, 334-337                  693-694
  stream, 630-632                        floating-point numbers, 334-337         Thumb instruction set, ARM,
Single instruction, single data          twos complement integers, 314-317            425-426
     (SISD) stream, 630-632            Superscalar processors, 304, 483,         TI 8800 Software Development
Single large expensive disk                  522-557                                  Board (SBD), 614-624
     (SLEP), 195                         Advanced RISC Machine (ARM)               arithmetic and logic unit (ALU),
Single-sided disk, 189                         Cortex-A8, 544-552                        621-624
Single-system image, 657                 branch prediction, 536                    control fields, 619-620
Skip instructions, 371                   CISC and RISC systems                     microinstruction format, 615-617
Small Computer System Interface                compared to, 483                    microprogrammed control units,
     (SCSI), 246                         committing (retiring) instructions,             614-624
Small-scale integration (SSI), 30-31           536-537                             microsequencer, 617-620
SMP, see Symmetric multiprocessors       design issues, 528-534                    registers, 619
     (SMP)                               development of, 523-524                   stacks, 619
Snoop control unit (SCU), 700,           execution of programs, 536-537          Time multiplexing, 90
     703-704                             implementation of programs, 537         Time-sharing operating systems
Snoopy protocols, cache                  in-order completion, 530                     (OS), 270-271
     coherence, 642                      instruction issue policy, 529-533       Timing 91-93, 108-109, 222, 578-581
Soft error, 169                          instruction-level parallelism and,        asynchronous, 92-93
Software, 26, 67-68, 640-641,                  304, 522-557                        bus interconnection, 91-93
     690-694                             Intel Pentium 4, 538-544                  diagrams, 108-109
  cache coherence solutions, 640-641     out-of-order completion, 530-533          Intel 8085 processor, 578-581
  database scaling applications,         parallelism limitations, 526-528,         I/O modules, 222
        691-692                                530-533                             synchronous, 91-92
```


## PDF page 881

```text
774      INDEX

Top-level computer structure, 14-15,       Ultra-large-scale integration             Vector floating-point (VFP)
     63-109                                     (ULSI), 34                                unit, 700
  execute cycle, 22, 69-74                 Unconditional branch instructions,        Very-large-scale integration
  fetch cycle, 21, 69-74                        23-24, 370-371                            (VLSI), 34
  functions, 10-13, 65-83                  Underflow, 330, 334, 342                  Virtual address fields, 291
  instruction cycle, 21-24, 69-74, 76-83   Unified cache memory, 140                 Virtual cache memory, 122-123, 151
  interconnections, 14-15, 83-104          Uniform memory access (UMA), 660          Virtual lanes, InfiniBand, 252-253
  timing diagrams, 108-109                 Uniprogramming, operating systems         Virtual memory, 283-285, 294-295
Trace cache fetch, Pentium 4                    (OS), 264, 27                          ARM address translation, 294-295
     processor, 540, 542                   Unit of transfer, 112-113                   demand paging, 283-284
Trace cache net instruction pointer,       Universal Automatic Computer                I/O memory management,
     Pentium 4 processor, 540-542               (UNIVAC), 25                                283-285, 294-295
Tracks, magnetic disks, 185, 190-191       USENET newsgroups, 5-6                      inverted page table structure,
Trailing edge, 108-109                     User/computer interfacing, OS,                   284-285
Transaction layer, 248                          261-262                                page replacement, 283-284
Transducer, I/O, 221                       User-visible registers, 435-437             Pentium II address fields, 291
Transfer of control operations, 364,       Utilities, OS, 261-262                    Von Neuman machine, 18-24, 66-68
     369-374
Transfer rate, 113-114                     Vacuum tubes, development of, 17-25       Watchdog, 699
Transfer time, magnetic disks, 192-193     Valve game threading, 693-694             Web site resources, 4-5, 57-59
Transistors, development of, 25-28         Variable-length instruction formats,      Wilkes control, 592-596
Translation lookaside buffer (TLB),             418-421                              Winchester disk format, 189, 191
     285-287, 293-294                      Variable-sized partitions, 279-280        Windows, register file size increase
Transport layer, 253                       VAX instruction format design,                using, 488-490, 511-513
True data (flow) dependency,                    420-421                              Words, 20, 112, 414
     parallelism, 526-528                  Vector computation, 664-676               Write after read (WAR)
Two-level cache memory, 151-157,             ALU instruction set, 674-676                dependency, 526-528
     639-640                                 chaining, 668-669                       Write after write (WAW)
Twos complement, 308-310, 312-327            compound instructions, 674                  dependency, 530-532
  arithmetic, 312-317                        IBM 3090 vector facility, 670-676       Write back technique, 137, 640
  division restoring algorithm,              multiple parallel processing, 669-670   Write hit/miss, 644-645
       325-327                               parallel processing, 666-667            Write mechanisms, magnetic disks,
  geometric depiction of, 316                pipelining approaches, 666-669              185-186
  multiplication, 319-324                    register-to-register organization,      Write policy, cache memory,
  operation, 313                                  671-674                                136-138
  representation, 308-310                    vector processing, 664-666              Write through technique, 136-137, 640
```
