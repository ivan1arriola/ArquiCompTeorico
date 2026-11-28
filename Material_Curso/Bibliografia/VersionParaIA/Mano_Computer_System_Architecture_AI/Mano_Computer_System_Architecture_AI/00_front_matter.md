# Front matter

Source: M. Morris Mano, Computer System Architecture, Third Edition. PDF pages 1–19.


<!-- PDF page 1 -->

                                                                             www.pearson.co.in




     This edition is manufactured in India and is authorized for sale only
in India, Bangladesh, Bhutan, Pakistan, Nepal, Sri Lanka and the Maldives.


<!-- PDF page 2 -->

                                           THIRD EDITION




                           COMPUTER SYSTEM
                            ARCHITECTURE




                                        M. Morris Mano
                                         California State University
                                                Los Angeles


<!-- PDF page 3 -->

         The author and publisher of this book have used their best efforts in preparing this book. These efforts include
         the development, research, and testing of the theories to determine their effectiveness. The author and
         publisher make no warranty of any kind, expressed or implied, with regard to these programs or the docu-
         mentation contained in this book. The author and publisher shall not be liable in any event for incidental or
         consequential damages in connection with, or arising out of the furnishing, performance, or use of these
         theories and programs.

         Authorized adaptation from the United States edition, entitled Computer System Architecture, Third Edition,
         ISBN: 0131755633 by Mano, Morris M., published by Pearson Education, Inc., © 1993

         Indian Subcontinent Adaptation
         Copyright © 2007 Dorling Kindersley (India) Pvt. Ltd.

         This book is sold subject to the condition that it shall not, by way of trade or otherwise, be lent, resold, hired
         out, or otherwise circulated without the publisher’s prior written consent in any form of binding or cover
         other than that in which it is published and without a similar condition including this condition being
         imposed on the subsequent purchaser and without limiting the rights under copyright reserved above, no
         part of this publication may be reproduced, stored in or introduced into a retrieval system, or transmitted in
         any form or by any means (electronic, mechanical, photocopying, recording or otherwise), without the prior
         written permission of both the copyright owner and the above-mentioned publisher of this book.

         No part of this eBook may be used or reproduced in any manner whatsoever without the publisher’s
         prior written consent.

         This eBook may or may not include all assets that were part of the print version. The publisher
         reserves the right to remove any material in this eBook at any time.

         ISBN 81-317-0070-4
         eISBN 978-93-325-7613-1

         First Impression, 2007

         This edition is manufactured in India and is authorized for sale only in India, Bangladesh, Bhutan, Pakistan,
         Nepal, Sri Lanka and the Maldives.

         Published by Dorling Kindersley (India) Pvt. Ltd., licensees of Pearson Education in South Asia.

         Head Office: 15th Floor, Tower-B, World Trade Tower, Plot No. 1, Block-C, Sector-16,
         Noida 201 301, Uttar Pradesh, India.
         Registered Office: 4th Floor, Software Block, Elnet Software City, TS-140, Block 2 & 9,
         Rajiv Gandhi Salai, Taramani, Chennai 600 113, Tamil Nadu, India.
         Fax: 080-30461003, Phone: 080-30461060
         www.pearson.co.in, Email: companysecretary.india@pearson.com


<!-- PDF page 4 -->

                                                 Contents


                                                       Preface              xv


                                                 CHAPTER ONE
                                              Digital Logic Circuits         1

                               1-1   Digital Computers                       1
                               1-2   Logic Gates                             5
                               1-3   Boolean Algebra                         7
                                     Complement of a Function       12
                               1-4   Map Simplification                     12
                                     Product-of-Sums Simplification    16
                                     Don’t-Care Conditions      18
                               1-5   Combinational Circuits                 20
                                     Half-Adder      21
                                     Full-Adder      22
                               1-6   Flip-Flops                             24
                                     SR Flip-Flop      24
                                     D Flip-Flop      25
                                     JK Flip-Flop      26
                                     T Flip-Flop     26
                                     Edge-Triggered Flip-Flops     27
                                     Excitation Tables      28
                               1-7   Sequential Circuits                    29
                                     Flip-Flop Input Equations     30
                                     State Table     31
                                     State Diagram       33
                                     Design Example        33
                                     Design Procedure       36
                                     Problems                               38
                                     References                             40



                                                          iii


<!-- PDF page 5 -->

         iv   Contents

                                                         CHAPTER TWO
                                                       Digital Components                          41

                                      2-1   Integrated Circuits                                    41
                                      2-2   Decoders                                               43
                                            NAND Gate Decoder           45
                                            Decoder Expansion        46
                                            Encoders        47
                                      2-3   Multiplexers                                           47
                                      2-4   Registers                                              50
                                            Register with Parallel Load      50
                                      2-5   Shift Registers                                        52
                                            Bidirectional Shift Register with Parallel Load   53
                                      2-6   Binary Counters                                        55
                                            Binary Counter with Parallel Load        56
                                      2-7   Memory Unit                                            59
                                            Random-Access Memory           60
                                            Read-Only Memory          61
                                            Types of ROMs        62
                                            Problems                                               63
                                            References                                             65



                                                       CHAPTER THREE
                                                       Data Representation                         67

                                      3-1   Data Types                                             67
                                            Number Systems        68
                                            Octal and Hexadecimal Numbers         69
                                            Decimal Representation        72
                                            Alphanumeric Representation        73
                                      3-2   Complements                                            74
                                            (r ⫺ 1)’s Complement       75
                                            (r’s) Complement      75
                                            Subtraction of Unsigned Numbers       76
                                      3-3   Fixed-Point Representation      77
                                            Integer Representation      78
                                            Arithmetic Addition      79
                                            Arithmetic Subtraction      80
                                            Overflow       80
                                            Decimal Fixed-Point Representation       81
                                      3-4   Floating-Point Representation                          83


<!-- PDF page 6 -->

                                                                                        Contents          v

                                        3-5    Other Binary Codes                            84
                                               Gray Code        85
                                               Other Decimal Codes    85
                                               Other Alphanumeric Codes        87
                                        3-6    Error Detection Codes                         87
                                               Problems      90
                                               References     91


                                                           CHAPTER FOUR
                                               Register Transfer and Microoperations         93

                                        4-1    Register Transfer Language                    93
                                        4-2    Register Transfer                             95
                                        4-3    Bus and Memory Transfers                      97
                                               Three-State Bus Buffers       100
                                               Memory Transfer         101
                                        4-4    Arithmetic Microoperations                 102
                                               Binary Adder        103
                                               Binary Adder-Subtractor        104
                                               Binary Incrementer        105
                                               Arithmetic Circuit      106
                                        4-5    Logic Microoperations                      108
                                               List of Logic Microoperations      109
                                               Hardware Implementation          111
                                               Some Applications        111
                                        4-6    Shift Microoperations                      114
                                               Hardware Implementation          115
                                        4-7    Arithmetic Logic Shift Unit                116
                                        4-8    Hardware Description Languages             118
                                               Introduction to VHDL         119
                                               Basic Framework and Syntax         119
                                               Problems                                   121
                                               References                                 124


                                                           CHAPTER FIVE
                                              Basic Computer Organization and Design      125

                                        5-1    Instruction Codes                          125
                                               Stored Program Organization       127
                                               Indirect Address   128


<!-- PDF page 7 -->

         vi   Contents

                                      5-2  Computer Registers                                129
                                           Common Bus System          131
                                      5-3 Computer Instructions                              134
                                           Instruction Set Completeness       136
                                      5-4 Timing and Control                                 137
                                      5-5 Instruction Cycle                                  141
                                           Fetch and Decode        141
                                           Determine the Type of Instruction       143
                                           Register-Reference Instructions      145
                                      5-6 Memory-Reference Instructions                      147
                                           AND to AC        147
                                           ADD to AC        148
                                           LDA: Load to AC         148
                                           STA: Store AC       149
                                           BUN: Branch Unconditionally         149
                                           BSA: Branch and Save Return Address         149
                                           ISZ: Increment and Skip if Zero       151
                                           Control Flowchart       151
                                      5-7 Input–Output and Interrupt                         152
                                           Input–Output Configuration        153
                                           Input–Output Instructions      154
                                           Program Interrupt       155
                                           Interrupt Cycle     158
                                      5-8 Complete Computer Description                      159
                                      5-9 Design of Basic Computer                           159
                                           Control Logic Gates       160
                                           Control of Registers and Memory        160
                                           Control of Single Flip-flops     164
                                           Control of Common Bus         164
                                      5-10 Design of Accumulator Logic                       166
                                           Control of AC Register       167
                                           Adder and Logic Circuit       168
                                           Problems                                          169
                                           References                                        173



                                                         CHAPTER SIX
                                              Programming the Basic Computer                 175

                                      6-1   Introduction                                     175
                                      6-2   Machine Language                                 176


<!-- PDF page 8 -->

                                                                                              Contents            vii

                                          6-3   Assembly Language                                  181
                                                Rules of the Language      181
                                                An Example       183
                                                Translation to Binary     184
                                          6-4   The Assembler                                      185
                                                Representation of Symbolic
                                                  Program in Memory        186
                                                First Pass    187
                                                Second Pass      189
                                          6-5   Program Loops                                      192
                                          6-6   Programming Arithmetic and Logic Operations        194
                                                Multiplication Program      195
                                                Double-Precision Addition      198
                                                Logic Operations      199
                                                Shift Operations     199
                                          6-7   Subroutines                                        200
                                                Subroutine Parameters and
                                                  Data Linkage      202
                                          6-8   Input–Output Programming                           205
                                                Character Manipulation       206
                                                Program Interrupt      207
                                                Problems                                           210
                                                References                                         213




                                                           CHAPTER SEVEN
                                                      Microprogrammed Control                      215

                                          7-1   Control Memory                                     215
                                          7-2   Address Sequencing                                 218
                                                Conditional Branching      219
                                                Mapping of Instruction     221
                                                Subroutines     222
                                          7-3   Microprogram Example                               222
                                                Computer Configuration       222
                                                Microinstruction Format     224
                                                Symbolic Microinstructions     227
                                                The Fetch Routine      228
                                                Symbolic Microprogram        229
                                                Binary Microprogram       231


<!-- PDF page 9 -->

         viii   Contents

                                      7-4   Design of Control Unit                              233
                                            Microprogram Sequencer       234
                                            Problems                                            237
                                            References                                          240




                                                       CHAPTER EIGHT
                                                     Central Processing Unit                    243

                                      8-1   Introduction                                        243
                                      8-2   General Register Organization                       244
                                            Control Word        245
                                            Examples of Microoperations        248
                                      8-3   Stack Organization                                  249
                                            Register Stack      249
                                            Memory Stack        251
                                            Reverse Polish Notation       253
                                            Evaluation of Arithmetic Expressions      255
                                      8-4   Instruction Formats                                 257
                                            Three-Address Instructions       260
                                            Two-Address Instructions       260
                                            One-Address Instructions       261
                                            Zero-Address Instructions      261
                                            RISC Instructions       261
                                      8-5   Addressing Modes                                    262
                                            Numerical Example         266
                                      8-6   Data Transfer and Manipulation                      268
                                            Data Transfer Instructions      269
                                            Data Manipulation Instructions       270
                                            Arithmetic Instructions      271
                                            Logical and Bit Manipulation Instructions     272
                                            Shift Instructions    273
                                      8-7   Program Control                                     275
                                            Status Bit Conditions      276
                                            Conditional Branch Instructions       277
                                            Subroutine Call and Return        280
                                            Program Interrupt       281
                                            Types of Interrupts      283
                                      8-8   Reduced Instruction Set Computer (RISC)             284
                                            CISC Characteristics       285
                                            RISC Characteristics       286


<!-- PDF page 10 -->

                                                                                              Contents           ix

                                                Overlapped Register Windows         287
                                                Berkeley RISC I     290
                                                Problems                                          293
                                                References                                        299



                                                            CHAPTER NINE
                                                    Pipeline and Vector Processing                301

                                         9-1    Parallel Processing                               301
                                         9-2    Pipelining                                        304
                                                General Considerations       306
                                         9-3    Arithmetic Pipeline                             309
                                         9-4    Instruction Pipeline                            312
                                                Example: Four-Segment Instruction Pipeline    313
                                                Data Dependency         315
                                                Handling of Branch Instructions    316
                                         9-5    RISC Pipeline                                   317
                                                Example: Three-Segment Instruction Pipeline    318
                                                Delayed Load        319
                                                Delayed Branch        320
                                         9-6    Vector Processing                                 321
                                                Vector Operations       323
                                                Matrix Multiplication      324
                                                Memory Interleaving        326
                                                Superscalar Processors      327
                                                Supercomputers        328
                                         9-7    Array Processors                                  329
                                                Attached Array Processor       329
                                                SIMD Array Processor        330
                                                Problems                                          331
                                                References                                        333


                                                            CHAPTER TEN
                                                          Computer Arithmetic                     335

                                         10-1   Introduction                                      335
                                         10-2   Addition and Subtraction                          336
                                                Addition and Subtraction with
                                                  Signed-Magnitude Data       337


<!-- PDF page 11 -->

         x   Contents

                                              Hardware Implementation          338
                                              Hardware Algorithm         339
                                              Addition and Subtraction with
                                                Signed-2’s Complement Data         340
                                       10-3   Multiplication Algorithms                        342
                                              Hardware Implementation for
                                                Signed-Magnitude Data         343
                                              Hardware Algorithm         344
                                              Booth Multiplication Algorithm       345
                                              Array Multiplier      348
                                       10-4   Division Algorithms                              350
                                              Hardware Implementation for
                                                Signed-Magnitude Data         351
                                              Divide Overflow       353
                                              Hardware Algorithm         354
                                              Other Algorithms       355
                                       10-5   Floating-Point Arithmetic Operations             356
                                              Basic Considerations      356
                                              Register Configuration      359
                                              Addition and Subtraction       360
                                              Multiplication     362
                                              Division     364
                                       10-6   Decimal Arithmetic Unit                          365
                                              BCD Adder        367
                                              BCD Subtraction        370
                                       10-7   Decimal Arithmetic Operations                    371
                                              Addition and Subtraction       373
                                              Multiplication     373
                                              Division     376
                                              Floating-Point Operations      378
                                              Problems                                         378
                                              References                                       382



                                                        CHAPTER ELEVEN
                                                    Input–Output Organization                  383

                                       11-1   Peripheral Devices                               383
                                              ASCII Alphanumeric Characters              385
                                       11-2   Input–Output Interface                           387
                                              I/O Bus and Interface Modules       388
                                              I/O versus Memory Bus     389


<!-- PDF page 12 -->

                                                                                              Contents             xi

                                                Isolated versus Memory-Mapped I/O        390
                                                Example of I/O Interface         391
                                         11-3   Asynchronous Data Transfer                          393
                                                Strobe Control       394
                                                Handshaking         395
                                                Asynchronous Serial Transfer         398
                                                Asynchronous Communication Interface        400
                                                First-In, First-Out Buffer     402
                                         11-4   Modes of Transfer                                   404
                                                Example of Programmed I/O            405
                                                Interrupt-Initiated I/O      408
                                                Software Considerations        408
                                         11-5   Priority Interrupt                                  409
                                                Daisy-Chaining Priority        410
                                                Parallel Priority Interrupt     411
                                                Priority Encoder       413
                                                Interrupt Cycle       414
                                                Software Routines        415
                                                Initial and Final Operations       416
                                         11-6   Direct Memory Access (DMA)                          417
                                                DMA Controller         418
                                                DMA Transfer         420
                                         11-7   Input–Output Processor (IOP)                        422
                                                CPU—IOP Communication              424
                                                IBM 370 I/O Channel          425
                                                Intel 8089 IOP       429
                                         11-8   Serial Communication                                431
                                                Character-Oriented Protocol         434
                                                Transmission Example          435
                                                Data Transparency         438
                                                Bit-Oriented Protocol       439
                                                Problems                                            441
                                                References                                          444




                                                         C H A P T E R T W E LV E
                                                         Memory Organization                        447

                                         12-1   Memory Hierarchy                                    447
                                         12-2   Main Memory                                         450
                                                RAM and ROM Chips          451


<!-- PDF page 13 -->

         xii   Contents

                                            Memory Address Map            452
                                            Memory Connection to CPU            454
                                     12-3   Auxiliary Memory                               454
                                            Magnetic Disks       456
                                            Magnetic Tape        457
                                     12-4   Associative Memory                             458
                                            Hardware Organization          459
                                            Match Logic        461
                                            Read Operation        462
                                            Write Operation        463
                                     12-5   Cache Memory                                   464
                                            Associative Mapping         466
                                            Direct Mapping        467
                                            Set-Associative Mapping         469
                                            Writing into Cache        470
                                            Cache Initialization      471
                                     12-6   Virtual Memory                                 471
                                            Address Space and Memory Space           472
                                            Address Mapping Using Pages          474
                                            Associative Memory Page Table          476
                                            Page Replacement         477
                                     12-7   Memory Management Hardware                     478
                                            Segmented-Page Mapping           479
                                            Numerical Example          481
                                            Memory Protection         484
                                            Problems                                       485
                                            References                                     488



                                                    CHAPTER THIRTEEN
                                                          Multiprocessors                  491

                                     13-1   Characteristics of Multiprocessors             491
                                     13-2   Interconnection Structures                     493
                                            Time-Shared Common Bus             493
                                            Multiport Memory          495
                                            Crossbar Switch        496
                                            Multistage Switching Network         498
                                            Hypercube Interconnection          500
                                     13-3   Interprocessor Arbitration                     502
                                            System Bus        502


<!-- PDF page 14 -->

                                                                                                Contents            xiii

                                                  Serial Arbitration Procedure    504
                                                  Parallel Arbitration Logic    505
                                                  Dynamic Arbitration Algorithms      507
                                           13-4   Interprocessor Communication
                                                  and Synchronization                                507
                                                  Interprocessor Synchronization    509
                                                  Mutual Exclusion with a Semaphore       509
                                                  Problems                                           511
                                                  References                                         512




                                                                     Index                           513


<!-- PDF page 15 -->

                          This page is intentionally left blank.


<!-- PDF page 16 -->

                                                      Preface


                      This book deals with computer architecture as well as computer organization and
                      design. Computer architecture is concerned with the structure and behavior of
                      the various functional modules of the computer and how they interact to provide
                      the processing needs of the user. Computer organization is concerned with the
                      way the hardware components are connected together to form a computer
                      system. Computer design is concerned with the development of the hardware for
                      the computer taking into consideration a given set of specifications.
                            The book provides the basic knowledge necessary to understand the
                      hardware operation of digital computers and covers the three subjects associ-
                      ated with computer hardware. Chapters 1 through 4 present the various digital
                      components used in the organization and design of digital computers.
                      Chapters 5 through 7 show the detailed steps that a designer must go through
                      in order to design an elementary basic computer. Chapters 8 through 10 deal
                      with the organization and architecture of the central processing unit. Chapters
                      11 and 12 present the organization and architecture of input–output and
                      memory. Chapter 13 introduces the concept of multiprocessing. The plan of
                      the book is to present the simpler material first and introduce the more
                      advanced subjects later. Thus, the first seven chapters cover material needed
                      for the basic understanding of computer organization, design, and programming
                      of a simple digital computer. The last six chapters present the organization and
                      architecture of the separate functional units of the digital computer with an
                      emphasis on more advanced topics.
                            The material in the third edition is organized in the same manner as in
                      the second edition and many of the features remain the same. The third
                      edition, however, offers several improvements over the second edition. All
                      chapters except two (6 and 10) have been completely revised to bring the
                      material up to date and to clarify the presentation. Two new chapters were
                      added: chapter 9 on pipeline and vector processing, and chapter 13 on
                      multiprocessors. Two sections deal with the reduced instruction set computer
                      (RISC). Chapter 5 has been revised completely to simplify and clarify the
                      design of the basic computer. New problems have been formulated for eleven
                      of the thirteen chapters.




                                                            xv


<!-- PDF page 17 -->

         xvi   Preface

                                       The physical organization of a particular computer including its registers,
                                the data flow, the microoperations, and control functions can be described
                                symbolically by means of a hardware description language. In this book we
                                develop a simple register transfer language and use it to specify various
                                computer operations in a concise and precise manner. The relation of the
                                register transfer language to the hardware organization and design of digital
                                computers is fully explained.
                                       The book does not assume prior knowledge of computer hardware and
                                the material can be understood without the need of prerequisites. However,
                                some experience in assembly language programming with a microcomputer
                                will make the material easier to understand. Chapters 1 through 3 can be
                                skipped if the reader is familiar with digital logic design.
                                       The following is a brief description of the subjects that are covered in
                                each chapter with an emphasis on the revisions that were made in the third
                                edition.
                                       Chapter 1 introduces the fundamental knowledge needed for the design
                                of digital systems constructed with individual gates and flip-flops. It covers
                                Boolean algebra, combinational circuits, and sequential circuits. This provides
                                the necessary background for understanding the digital circuits to be presented.
                                       Chapter 2 explains in detail the logical operation of the most common
                                standard digital components. It includes decoders, multiplexers, registers,
                                counters, and memories. These digital components are used as building blocks
                                for the design of larger units in the chapters that follow.
                                       Chapter 3 shows how the various data types found in digital computers
                                are represented in binary form in computer registers. Emphasis is on the rep-
                                resentation of numbers employed in arithmetic operations, and on the binary
                                coding of symbols used in data processing.
                                       Chapter 4 introduces a register transfer language and shows how it is
                                used to express microoperations in symbolic form. Symbols are defined for
                                arithmetic, logic, and shift microoperations. A composite arithmetic logic shift
                                unit is developed to show the hardware design of the most common micro-
                                operations.
                                       Chapter 5 presents the organization and design of a basic digital com-
                                puter. Although the computer is simple compared to commercial computers,
                                it nevertheless encompasses enough functional capabilities to demonstrate the
                                power of a stored program general purpose device. Register transfer language
                                is used to describe the internal operation of the computer and to specify the
                                requirements for its design. The basic computer uses the same set of instruc-
                                tions as in the second edition but its hardware organization and design has
                                been completely revised. By going through the detailed steps of the design
                                presented in this chapter, the student will be able to understand the inner
                                workings of digital computers.
                                       Chapter 6 utilizes the twenty five instructions of the basic computer to
                                illustrate techniques used in assembly language programming. Programming
                                examples are presented for a number of data processing tasks. The relationship


<!-- PDF page 18 -->

                                                                                                    Preface         xvii

                                 between binary programs and symbolic code is explained by examples. The
                                 basic operations of an assembler are presented to show the translation from
                                 symbolic code to an equivalent binary program.
                                        Chapter 7 introduces the concept of microprogramming. A specific
                                 microprogrammed control unit is developed to show by example how to write
                                 microcode for a typical set of instructions. The design of the control unit is
                                 carried-out in detail including the hardware for the microprogram sequencer.
                                        Chapter 8 deals with the central processing unit (CPU). An execution unit
                                 with common buses and an arithmetic logic unit is developed to show the gen-
                                 eral register organization of a typical CPU. The operation of a memory stack is
                                 explained and some of its applications are demonstrated. Various instruction
                                 formats are illustrated together with a variety of addressing modes. The most
                                 common instructions found in computers are enumerated with an explanation
                                 of their function. The last section introduces the reduced instruction set computer
                                 (RISC) concept and discusses its characteristics and advantages.
                                        Chapter 9 on pipeline and vector processing is a new chapter in the third
                                 edition. (The material on arithmetic operations from the second edition has
                                 been moved to Chapter 10.) The concept of pipelining is explained and the
                                 way it can speed-up processing is illustrated with several examples. Both arith-
                                 metic and instruction pipeline is considered. It is shown how RISC processors
                                 can achieve single-cycle instruction execution by using an efficient instruction
                                 pipeline together with the delayed load and delayed branch techniques.
                                 Vector processing is introduced and examples are shown of floating-point
                                 operations using pipeline procedures.
                                        Chapter 10 presents arithmetic algorithms for addition, subtraction, mul-
                                 tiplication, and division and shows the procedures for implementing them
                                 with digital hardware. Procedures are developed for signed-magnitude and
                                 signed-2’s complement fixed-point numbers, for floating-point binary num-
                                 bers, and for binary coded decimal (BCD) numbers. The algorithms are
                                 presented by means of flowcharts that use the register transfer language to
                                 specify the sequence of microoperations and control decisions required for
                                 their implementation.
                                        Chapter 11 discusses the techniques that computers use to communicate
                                 with input and output devices. Interface units are presented to show the way
                                 that the processor interacts with external peripherals. The procedure for asyn-
                                 chronous transfer of either parallel or serial data is explained. Four modes of
                                 transfer are discussed: programmed I/O, interrupt initiated transfer, direct
                                 memory access, and the use of input–output processors. Specific examples
                                 illustrate procedures for serial data transmission.
                                        Chapter 12 introduces the concept of memory hierarchy, composed
                                 of cache memory, main memory, and auxiliary memory such as magnetic
                                 disks. The organization and operation of associative memories is explained
                                 in detail. The concept of memory management is introduced through the
                                 presentation of the hardware requirements tor a cache memory and a virtual
                                 memory system.


<!-- PDF page 19 -->

         xviii   Preface

                                      Chapter 13 presents the basic characteristics of mutiprocessors. Various
                                interconnection structures are presented. The need for interprocessor arbitration,
                                communication, and synchronization is discussed.
                                      Every chapter includes a set of problems and a list of references. Some
                                of the problems serve as exercises for the material covered in the chapter.
                                Others are of a more advanced nature and are intended to provide practice in
                                solving problems associated with computer hardware architecture and design.
                                A solutions manual is available for the instructor from the publisher.
                                      The book is suitable for a course in computer hardware systems in an
                                electrical engineering, computer engineering, or computer science department.
                                Parts of the book can be used in a variety of ways: as a first course in computer
                                hardware by covering Chapters 1 through 7; as a course in computer organiza-
                                tion and design with previous knowledge of digital logic design by reviewing
                                Chapter 4 and then covering chapters 5 through 13; as a course in computer
                                organization and architecture that covers the five functional units of digital
                                computers including control (Chapter 7), processing unit (Chapters 8 and 9),
                                arithmetic operations (Chapter 10), input–output (Chapter 11), and memory
                                (Chapter 12). The book is also suitable for self-study by engineers and scientists
                                who need to acquire the basic knowledge of computer hardware architecture.


                                Acknowledgments
                                My thanks goes to those who reviewed the text: particularly Professor Thomas
                                L. Casavant of the University of Iowa; Professor Murray R. Berkowitz of
                                George Mason University; Professor Cem Ersoy of Brooklyn Polytechnic
                                University; Professor Upkar Varshney of the University of Missouri, Kansas
                                City; Professor Karan Watson of Texas A&M University, and Professor Scott
                                F. Midkiff of the Virginia Polytechnic Institute.

                                                                                                M. Morris Mano

                                I am grateful to K. Raja Kumar, Assistant Professor, Department of Computer
                                Science and Systems Engineering, Andhra University, Visakhapatnam, for
                                typing and incorporating the changes made in the text. I am also thankful to
                                my wife, P. Rama Lakshmi, and children, Ravi Kumar and Rajani, for their
                                support.

                                                                                               P. Seetha Ramiah

                                The publishers would like to thank P. Seetha Ramaiah, Professor, Department
                                of Computer Science and Systems Engineering, Andhra University,
                                Visakhapatnam, for his valuable suggestions and inputs in enhancing the
                                content of this book to suit the requirements of Indian universities.
