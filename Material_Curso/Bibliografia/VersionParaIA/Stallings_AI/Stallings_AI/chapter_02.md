# Computer Evolution and Performance

Source: William Stallings, Computer Organization and Architecture, 8th edition (2010).


## PDF page 39

```text
                                            CHAPTER

COMPUTER EVOLUTION
AND PERFORMANCE
     2.1   A Brief History of Computers
                The First Generation: Vacuum Tubes
                The Second Generation: Transistors
                The Third Generation: Integrated Circuits
                Later Generations
     2.2   Designing for Performance
                Microprocessor Speed
                Performance Balance
                Improvements in Chip Organization and Architecture
     2.3   The Evolution of the Intel x86 Architecture
     2.4   Embedded Systems and the ARM
                Embedded Systems
                ARM Evolution
     2.5   Performance Assessment
                Clock Speed and Instructions per Second
                Benchmarks
                Amdahl’s Law
     2.6   Recommended Reading and Web Sites
     2.7   Key Terms, Review Questions, and Problems




16
```


## PDF page 40

```text
                                  KEY POINTS
    ◆ The evolution of computers has been characterized by increasing processor
      speed, decreasing component size, increasing memory size, and increasing
      I/O capacity and speed.
    ◆ One factor responsible for the great increase in processor speed is the
      shrinking size of microprocessor components; this reduces the distance be-
      tween components and hence increases speed. However, the true gains in
      speed in recent years have come from the organization of the processor, in-
      cluding heavy use of pipelining and parallel execution techniques and the
      use of speculative execution techniques (tentative execution of future in-
      structions that might be needed). All of these techniques are designed to
      keep the processor busy as much of the time as possible.
    ◆ A critical issue in computer system design is balancing the performance of
      the various elements so that gains in performance in one area are not hand-
      icapped by a lag in other areas. In particular, processor speed has increased
      more rapidly than memory access time. A variety of techniques is used to
      compensate for this mismatch, including caches, wider data paths from
      memory to processor, and more intelligent memory chips.



   We begin our study of computers with a brief history. This history is itself interest-
   ing and also serves the purpose of providing an overview of computer structure
   and function. Next, we address the issue of performance. A consideration of the
   need for balanced utilization of computer resources provides a context that is use-
   ful throughout the book. Finally, we look briefly at the evolution of the two sys-
   tems that serve as key examples throughout the book: the Intel x86 and ARM
   processor families.



2.1 A BRIEF HISTORY OF COMPUTERS

   The First Generation:Vacuum Tubes
   ENIAC The ENIAC (Electronic Numerical Integrator And Computer), designed
   and constructed at the University of Pennsylvania, was the world’s first general-
   purpose electronic digital computer. The project was a response to U.S. needs during
   World War II. The Army’s Ballistics Research Laboratory (BRL), an agency respon-
   sible for developing range and trajectory tables for new weapons, was having diffi-
   culty supplying these tables accurately and within a reasonable time frame. Without
   these firing tables, the new weapons and artillery were useless to gunners. The BRL
   employed more than 200 people who, using desktop calculators, solved the neces-
   sary ballistics equations. Preparation of the tables for a single weapon would take
   one person many hours, even days.
```


## PDF page 41

```text
             John Mauchly, a professor of electrical engineering at the University of
       Pennsylvania, and John Eckert, one of his graduate students, proposed to build a
       general-purpose computer using vacuum tubes for the BRL’s application. In 1943,
       the Army accepted this proposal, and work began on the ENIAC. The resulting
       machine was enormous, weighing 30 tons, occupying 1500 square feet of floor
       space, and containing more than 18,000 vacuum tubes. When operating, it con-
       sumed 140 kilowatts of power. It was also substantially faster than any electro-
       mechanical computer, capable of 5000 additions per second.
             The ENIAC was a decimal rather than a binary machine. That is, numbers
       were represented in decimal form, and arithmetic was performed in the decimal sys-
       tem. Its memory consisted of 20 “accumulators,” each capable of holding a 10-digit
       decimal number. A ring of 10 vacuum tubes represented each digit. At any time,
       only one vacuum tube was in the ON state, representing one of the 10 digits. The
       major drawback of the ENIAC was that it had to be programmed manually by set-
       ting switches and plugging and unplugging cables.
             The ENIAC was completed in 1946, too late to be used in the war effort. In-
       stead, its first task was to perform a series of complex calculations that were used to
       help determine the feasibility of the hydrogen bomb. The use of the ENIAC for a
       purpose other than that for which it was built demonstrated its general-purpose
       nature. The ENIAC continued to operate under BRL management until 1955, when
       it was disassembled.

       THE VON NEUMANN MACHINE The task of entering and altering programs for the
       ENIAC was extremely tedious. The programming process could be facilitated if the
       program could be represented in a form suitable for storing in memory alongside
       the data. Then, a computer could get its instructions by reading them from memory,
       and a program could be set or altered by setting the values of a portion of memory.
             This idea, known as the stored-program concept, is usually attributed to the
       ENIAC designers, most notably the mathematician John von Neumann, who was a
       consultant on the ENIAC project. Alan Turing developed the idea at about the same
       time. The first publication of the idea was in a 1945 proposal by von Neumann for a
       new computer, the EDVAC (Electronic Discrete Variable Computer).
             In 1946, von Neumann and his colleagues began the design of a new stored-
       program computer, referred to as the IAS computer, at the Princeton Institute for
       Advanced Studies. The IAS computer, although not completed until 1952, is the pro-
       totype of all subsequent general-purpose computers.
             Figure 2.1 shows the general structure of the IAS computer (compare to mid-
       dle portion of Figure 1.4). It consists of
          • A main memory, which stores both data and instructions1
          • An arithmetic and logic unit (ALU) capable of operating on binary data



       1
         In this book, unless otherwise noted, the term instruction refers to a machine instruction that is
       directly interpreted and executed by the processor, in contrast to an instruction in a high-level lan-
       guage, such as Ada or C++, which must first be compiled into a series of machine instructions before
       being executed.
```


## PDF page 42

```text
                                Central Processing Unit (CPU)



                                       Arithmetic-
                                          logic
                                        unit (CA)

                                                                  I/O
                  Main
                                                                 Equip-
                 memory
                                                                  ment
                  (M)
                                                                 (I, O)

                                        Program
                                         control
                                        unit (CC)




               Figure 2.1   Structure of the IAS Computer



   • A control unit, which interprets the instructions in memory and causes them to
     be executed
   • Input and output (I/O) equipment operated by the control unit
     This structure was outlined in von Neumann’s earlier proposal, which is worth
quoting at this point [VONN45]:

               2.2 First: Because the device is primarily a computer, it will
        have to perform the elementary operations of arithmetic most fre-
        quently. These are addition, subtraction, multiplication and divi-
        sion. It is therefore reasonable that it should contain specialized
        organs for just these operations.
               It must be observed, however, that while this principle as
        such is probably sound, the specific way in which it is realized re-
        quires close scrutiny. At any rate a central arithmetical part of the
        device will probably have to exist and this constitutes the first spe-
        cific part: CA.
               2.3 Second: The logical control of the device, that is, the
        proper sequencing of its operations, can be most efficiently carried
        out by a central control organ. If the device is to be elastic, that is, as
        nearly as possible all purpose, then a distinction must be made be-
        tween the specific instructions given for and defining a particular
        problem, and the general control organs which see to it that these
        instructions—no matter what they are—are carried out. The for-
        mer must be stored in some way; the latter are represented by def-
        inite operating parts of the device. By the central control we mean
        this latter function only, and the organs which perform it form the
        second specific part: CC.
```


## PDF page 43

```text
                         2.4 Third: Any device which is to carry out long and compli-
                  cated sequences of operations (specifically of calculations) must
                  have a considerable memory . . .
                         (b) The instructions which govern a complicated problem
                  may constitute considerable material, particularly so, if the code is
                  circumstantial (which it is in most arrangements). This material
                  must be remembered.
                         At any rate, the total memory constitutes the third specific
                  part of the device: M.
                         2.6 The three specific parts CA, CC (together C), and M cor-
                  respond to the associative neurons in the human nervous system. It
                  remains to discuss the equivalents of the sensory or afferent and the
                  motor or efferent neurons. These are the input and output organs of
                  the device.
                         The device must be endowed with the ability to maintain
                  input and output (sensory and motor) contact with some specific
                  medium of this type. The medium will be called the outside record-
                  ing medium of the device: R.
                         2.7 Fourth: The device must have organs to transfer . . . infor-
                  mation from R into its specific parts C and M. These organs form
                  its input, the fourth specific part: I. It will be seen that it is best to
                  make all transfers from R (by I) into M and never directly from C.
                         2.8 Fifth: The device must have organs to transfer . . . from its
                  specific parts C and M into R. These organs form its output, the fifth
                  specific part: O. It will be seen that it is again best to make all trans-
                  fers from M (by O) into R, and never directly from C.

              With rare exceptions, all of today’s computers have this same general structure
       and function and are thus referred to as von Neumann machines. Thus, it is worth-
       while at this point to describe briefly the operation of the IAS computer [BURK46].
       Following [HAYE98], the terminology and notation of von Neumann are changed
       in the following to conform more closely to modern usage; the examples and illus-
       trations accompanying this discussion are based on that latter text.
              The memory of the IAS consists of 1000 storage locations, called words, of
       40 binary digits (bits) each.2 Both data and instructions are stored there. Numbers
       are represented in binary form, and each instruction is a binary code. Figure 2.2
       illustrates these formats. Each number is represented by a sign bit and a 39-bit value.
       A word may also contain two 20-bit instructions, with each instruction consisting of
       an 8-bit operation code (opcode) specifying the operation to be performed and a
       12-bit address designating one of the words in memory (numbered from 0 to 999).
              The control unit operates the IAS by fetching instructions from memory and
       executing them one at a time. To explain this, a more detailed structure diagram is


       2
         There is no universal definition of the term word. In general, a word is an ordered set of bytes or bits that
       is the normal unit in which information may be stored, transmitted, or operated on within a given com-
       puter. Typically, if a processor has a fixed-length instruction set, then the instruction length equals the
       word length.
```


## PDF page 44

```text
  0 1                                                                                             39




Sign bit                                       (a) Number word



                     Left instruction                                    Right instruction


  0                    8                                20                  28                    39




           Opcode                   Address                     Opcode                  Address


                                              (b) Instruction word
Figure 2.2    IAS Memory Formats



           needed, as indicated in Figure 2.3. This figure reveals that both the control unit and
           the ALU contain storage locations, called registers, defined as follows:
              • Memory buffer register (MBR): Contains a word to be stored in memory or
                sent to the I/O unit, or is used to receive a word from memory or from the
                I/O unit.
              • Memory address register (MAR): Specifies the address in memory of the
                word to be written from or read into the MBR.
              • Instruction register (IR): Contains the 8-bit opcode instruction being exe-
                cuted.
              • Instruction buffer register (IBR): Employed to hold temporarily the right-
                hand instruction from a word in memory.
              • Program counter (PC): Contains the address of the next instruction-pair to be
                fetched from memory.
              • Accumulator (AC) and multiplier quotient (MQ): Employed to hold tem-
                porarily operands and results of ALU operations. For example, the result of
                multiplying two 40-bit numbers is an 80-bit number; the most significant
                40 bits are stored in the AC and the least significant in the MQ.
                 The IAS operates by repetitively performing an instruction cycle, as shown in
           Figure 2.4. Each instruction cycle consists of two subcycles. During the fetch cycle,
           the opcode of the next instruction is loaded into the IR and the address portion is
           loaded into the MAR. This instruction may be taken from the IBR, or it can be ob-
           tained from memory by loading a word into the MBR, and then down to the IBR,
           IR, and MAR.
                 Why the indirection? These operations are controlled by electronic circuitry
           and result in the use of data paths. To simplify the electronics, there is only one
```


## PDF page 45

```text
                     Arithmetic-logic unit (ALU)

                        AC                          MQ


                                                                            Input–
                                 Arithmetic-logic
                                                                            output
                                     circuits
                                                                          equipment




                                      MBR




                                                                                   Instructions
                                                                                   and data




                      IBR                           PC




                                                                           Main
                      IR                            MAR                   memory
                                                                            M




                      Control        • Control
                      circuits       • signals
                                     •                        Addresses

                           Program control unit

            Figure 2.3 Expanded Structure of IAS Computer


       register that is used to specify the address in memory for a read or write and only
       one register used for the source or destination.
              Once the opcode is in the IR, the execute cycle is performed. Control circuitry in-
       terprets the opcode and executes the instruction by sending out the appropriate con-
       trol signals to cause data to be moved or an operation to be performed by the ALU.
              The IAS computer had a total of 21 instructions, which are listed in Table 2.1.
       These can be grouped as follows:
          • Data transfer: Move data between memory and ALU registers or between two
            ALU registers.
```


## PDF page 46

```text
                                         Start




                                        Is next
                              Yes                       No
                                     instruction                  MAR     PC
                     No memory         in IBR?
 Fetch                 access
 cycle                required                                   MBR     M(MAR)



                                                                      Left
           IR IBR (0:7)           IR MBR (20:27) No               instruction        Yes IBR MBR (20:39)
                                                                                           IR MBR (0:7)
          MAR IBR (8:19)         MAR MBR (28:39)                   required?
                                                                                         MAR MBR (8:19)




                                    PC       PC + 1

                                               Decode instruction in IR

     AC      M(X)         Go to M(X, 0:19)             If AC > 0 then           AC     AC + M(X)
                                                      go to M(X, 0:19)

Execution                                                  Yes
                                                                   Is AC > 0?
  cycle


          MBR       M(MAR)            PC      MAR                                         MBR      M(MAR)



             AC     MBR                                                                   AC    AC + MBR




   M(X) = contents of memory location whose address is X
   (i:j) = bits i through j
Figure 2.4 Partial Flowchart of IAS Operation




            • Unconditional branch: Normally, the control unit executes instructions in se-
              quence from memory. This sequence can be changed by a branch instruction,
              which facilitates repetitive operations.
            • Conditional branch: The branch can be made dependent on a condition, thus
              allowing decision points.
            • Arithmetic: Operations performed by the ALU.
            • Address modify: Permits addresses to be computed in the ALU and then in-
              serted into instructions stored in memory. This allows a program considerable
              addressing flexibility.
```


## PDF page 47

```text
Table 2.1 The IAS Instruction Set

  Instruction                   Symbolic
     Type         Opcode      Representation                            Description

                  00001010   LOAD MQ             Transfer contents of register MQ to the accumulator AC
                  00001001   LOAD MQ,M(X)        Transfer contents of memory location X to MQ
                  00100001   STOR M(X)           Transfer contents of accumulator to memory location X
 Data transfer    00000001   LOAD M(X)           Transfer M(X) to the accumulator
                  00000010   LOAD - M(X)         Transfer - M(X) to the accumulator
                  00000011   LOAD |M(X)|         Transfer absolute value of M(X) to the accumulator
                  00000100   LOAD - |M(X)|       Transfer - |M(X)| to the accumulator

 Unconditional    00001101   JUMP M(X,0:19)      Take next instruction from left half of M(X)
 branch           00001110   JUMP M(X,20:39)     Take next instruction from right half of M(X)
                  00001111   JUMP + M(X,0:19)    If number in the accumulator is nonnegative, take next in-
 Conditional                                     struction from left half of M(X)
 branch           00010000   JUMP + M(X,20:39)   If number in the accumulator is nonnegative, take next
                                                 instruction from right half of M(X)
                  00000101   ADD M(X)            Add M(X) to AC; put the result in AC
                  00000111   ADD |M(X)|          Add |M(X)| to AC; put the result in AC
                  00000110   SUB M(X)            Subtract M(X) from AC; put the result in AC
                  00001000   SUB |M(X)|          Subtract |M(X)| from AC; put the remainder in AC
 Arithmetic       00001011   MUL M(X)            Multiply M(X) by MQ; put most significant bits of result
                                                 in AC, put least significant bits in MQ
                  00001100   DIV M(X)            Divide AC by M(X); put the quotient in MQ and the
                                                 remainder in AC
                  00010100   LSH                 Multiply accumulator by 2; i.e., shift left one bit position
                  00010101   RSH                 Divide accumulator by 2; i.e., shift right one position
                  00010010   STOR M(X,8:19)      Replace left address field at M(X) by 12 rightmost bits
 Address                                         of AC
 modify           00010011   STOR M(X,28:39)     Replace right address field at M(X) by 12 rightmost
                                                 bits of AC




                 Table 2.1 presents instructions in a symbolic, easy-to-read form. Actually, each
           instruction must conform to the format of Figure 2.2b. The opcode portion (first
           8 bits) specifies which of the 21 instructions is to be executed. The address portion
           (remaining 12 bits) specifies which of the 1000 memory locations is to be involved in
           the execution of the instruction.
                 Figure 2.4 shows several examples of instruction execution by the control unit.
           Note that each operation requires several steps. Some of these are quite elaborate.
           The multiplication operation requires 39 suboperations, one for each bit position ex-
           cept that of the sign bit.
           COMMERCIAL COMPUTERS The 1950s saw the birth of the computer industry with
           two companies, Sperry and IBM, dominating the marketplace.
```


## PDF page 48

```text
       In 1947, Eckert and Mauchly formed the Eckert-Mauchly Computer Corpora-
tion to manufacture computers commercially. Their first successful machine was the
UNIVAC I (Universal Automatic Computer), which was commissioned by the
Bureau of the Census for the 1950 calculations. The Eckert-Mauchly Computer Cor-
poration became part of the UNIVAC division of Sperry-Rand Corporation, which
went on to build a series of successor machines.
       The UNIVAC I was the first successful commercial computer. It was intended
for both scientific and commercial applications. The first paper describing the sys-
tem listed matrix algebraic computations, statistical problems, premium billings
for a life insurance company, and logistical problems as a sample of the tasks it could
perform.
       The UNIVAC II, which had greater memory capacity and higher performance
than the UNIVAC I, was delivered in the late 1950s and illustrates several trends that
have remained characteristic of the computer industry. First, advances in technology
allow companies to continue to build larger, more powerful computers. Second, each
company tries to make its new machines backward compatible3 with the older ma-
chines. This means that the programs written for the older machines can be executed
on the new machine. This strategy is adopted in the hopes of retaining the customer
base; that is, when a customer decides to buy a newer machine, he or she is likely to
get it from the same company to avoid losing the investment in programs.
       The UNIVAC division also began development of the 1100 series of comput-
ers, which was to be its major source of revenue. This series illustrates a distinction
that existed at one time. The first model, the UNIVAC 1103, and its successors for
many years were primarily intended for scientific applications, involving long and
complex calculations. Other companies concentrated on business applications, which
involved processing large amounts of text data. This split has largely disappeared,
but it was evident for a number of years.
       IBM, then the major manufacturer of punched-card processing equipment, de-
livered its first electronic stored-program computer, the 701, in 1953. The 701 was in-
tended primarily for scientific applications [BASH81]. In 1955, IBM introduced the
companion 702 product, which had a number of hardware features that suited it to
business applications. These were the first of a long series of 700/7000 computers
that established IBM as the overwhelmingly dominant computer manufacturer.

The Second Generation: Transistors
The first major change in the electronic computer came with the replacement of the
vacuum tube by the transistor. The transistor is smaller, cheaper, and dissipates less
heat than a vacuum tube but can be used in the same way as a vacuum tube to con-
struct computers. Unlike the vacuum tube, which requires wires, metal plates, a glass
capsule, and a vacuum, the transistor is a solid-state device, made from silicon.
      The transistor was invented at Bell Labs in 1947 and by the 1950s had launched
an electronic revolution. It was not until the late 1950s, however, that fully transis-
torized computers were commercially available. IBM again was not the first


3
 Also called downward compatible. The same concept, from the point of view of the older system, is
referred to as upward compatible, or forward compatible.
```


## PDF page 49

```text
Table 2.2 Computer Generations

                        Approximate                                                      Typical Speed
 Generation               Dates                        Technology                    (operations per second)

      1                   1946–1957             Vacuum tube                                        40,000
      2                   1958–1964             Transistor                                        200,000
      3                   1965–1971             Small and medium scale                          1,000,000
                                                integration
      4                   1972–1977             Large scale integration                        10,000,000
      5                   1978–1991             Very large scale integration                  100,000,000
      6                     1991–               Ultra large scale integration               1,000,000,000




          company to deliver the new technology. NCR and, more successfully, RCA were the
          front-runners with some small transistor machines. IBM followed shortly with the
          7000 series.
                The use of the transistor defines the second generation of computers. It has be-
          come widely accepted to classify computers into generations based on the fundamen-
          tal hardware technology employed (Table 2.2). Each new generation is characterized
          by greater processing performance, larger memory capacity, and smaller size than the
          previous one.
                But there are other changes as well. The second generation saw the introduc-
          tion of more complex arithmetic and logic units and control units, the use of high-
          level programming languages, and the provision of system software with the
          computer.
                The second generation is noteworthy also for the appearance of the Digital
          Equipment Corporation (DEC). DEC was founded in 1957 and, in that year, deliv-
          ered its first computer, the PDP-1. This computer and this company began the mini-
          computer phenomenon that would become so prominent in the third generation.
          THE IBM 7094 From the introduction of the 700 series in 1952 to the introduction
          of the last member of the 7000 series in 1964, this IBM product line underwent an
          evolution that is typical of computer products. Successive members of the product
          line show increased performance, increased capacity, and/or lower cost.
                 Table 2.3 illustrates this trend. The size of main memory, in multiples of 210 36-bit
          words, grew from 2K (1K = 210) to 32K words,4 while the time to access one word of
          memory, the memory cycle time, fell from 30 ms to 1.4 ms. The number of opcodes
          grew from a modest 24 to 185.
                 The final column indicates the relative execution speed of the central process-
          ing unit (CPU). Speed improvements are achieved by improved electronics (e.g., a
          transistor implementation is faster than a vacuum tube implementation) and more
          complex circuitry. For example, the IBM 7094 includes an Instruction Backup Reg-
          ister, used to buffer the next instruction. The control unit fetches two adjacent words


          4
          A discussion of the uses of numerical prefixes, such as kilo and giga, is contained in a supporting docu-
          ment at the Computer Science Student Resource Site at WilliamStallings.com/StudentSupport.html.
```


## PDF page 50

```text
     Table 2.3 Example members of the IBM 700/7000 Series

                                                                                                                  I/O     Instruc-
                              CPU         Memory         Cycle              Number    Number      Hardwired     Overlap     tion       Speed
      Model       First      Tech-         Tech-         Time    Memory       of      of Index    Floating-     (Chan-     Fetch     (relative
      Number     Delivery    nology       nology         ( Ms)   Size (K)   Opcodes   Registers     Point        nels)    Overlap     to 701)

       701         1952     Vacuum       Electrostatic    30       2–4         24         0       no              no        no          1
                            tubes        tubes
       704         1955     Vacuum       Core             12       4–32        80         3       yes             no        no          2.5
                            tubes
       709         1958     Vacuum       Core             12        32        140         3       yes             yes       no          4
                            tubes
       7090        1960     Transistor   Core            2.18       32        169         3       yes             yes       no          25
       7094 I      1962     Transistor   Core              2        32        185         7       yes (double     yes       yes         30
                                                                                                  precision)
       7094 II     1964     Transistor   Core             1.4       32        185         7       yes (double     yes       yes         50
                                                                                                  precision)
27
```


## PDF page 51

```text
                                                                      Mag tape
                                                                       units
                          CPU
                                                                       Card
                                                   Data                punch
                                                  channel
                                                                        Line
                                                                       printer

                                                                        Card
                                                                       reader

                                                                        Drum
                         Multi                     Data
                         plexor                   channel
                                                                        Disk

                                                   Data
                                                                        Disk
                                                  channel

                                                                       Hyper
                                                                       tapes
                        Memory                     Data             Teleprocessing
                                                  channel             equipment

                    Figure 2.5 An IBM 7094 Configuration


       from memory for an instruction fetch. Except for the occurrence of a branching in-
       struction, which is typically infrequent, this means that the control unit has to access
       memory for an instruction on only half the instruction cycles. This prefetching sig-
       nificantly reduces the average instruction cycle time.
             The remainder of the columns of Table 2.3 will become clear as the text proceeds.
             Figure 2.5 shows a large (many peripherals) configuration for an IBM 7094,
       which is representative of second-generation computers [BELL71]. Several differ-
       ences from the IAS computer are worth noting. The most important of these is the
       use of data channels. A data channel is an independent I/O module with its own
       processor and its own instruction set. In a computer system with such devices, the
       CPU does not execute detailed I/O instructions. Such instructions are stored in a
       main memory to be executed by a special-purpose processor in the data channel it-
       self.The CPU initiates an I/O transfer by sending a control signal to the data channel,
       instructing it to execute a sequence of instructions in memory. The data channel per-
       forms its task independently of the CPU and signals the CPU when the operation is
       complete. This arrangement relieves the CPU of a considerable processing burden.
             Another new feature is the multiplexor, which is the central termination point for
       data channels, the CPU, and memory. The multiplexor schedules access to the memory
       from the CPU and data channels, allowing these devices to act independently.

       The Third Generation: Integrated Circuits
       A single, self-contained transistor is called a discrete component. Throughout the
       1950s and early 1960s, electronic equipment was composed largely of discrete
```


## PDF page 52

```text
components—transistors, resistors, capacitors, and so on. Discrete components were
manufactured separately, packaged in their own containers, and soldered or wired
together onto masonite-like circuit boards, which were then installed in computers,
oscilloscopes, and other electronic equipment. Whenever an electronic device called
for a transistor, a little tube of metal containing a pinhead-sized piece of silicon had
to be soldered to a circuit board. The entire manufacturing process, from transistor
to circuit board, was expensive and cumbersome.
      These facts of life were beginning to create problems in the computer industry.
Early second-generation computers contained about 10,000 transistors. This figure
grew to the hundreds of thousands, making the manufacture of newer, more power-
ful machines increasingly difficult.
      In 1958 came the achievement that revolutionized electronics and started the
era of microelectronics: the invention of the integrated circuit. It is the integrated
circuit that defines the third generation of computers. In this section we provide a
brief introduction to the technology of integrated circuits. Then we look at perhaps
the two most important members of the third generation, both of which were intro-
duced at the beginning of that era: the IBM System/360 and the DEC PDP-8.
MICROELECTRONICS Microelectronics means, literally, “small electronics.” Since
the beginnings of digital electronics and the computer industry, there has been a
persistent and consistent trend toward the reduction in size of digital electronic cir-
cuits. Before examining the implications and benefits of this trend, we need to say
something about the nature of digital electronics. A more detailed discussion is
found in Chapter 20.
       The basic elements of a digital computer, as we know, must perform storage,
movement, processing, and control functions. Only two fundamental types of com-
ponents are required (Figure 2.6): gates and memory cells. A gate is a device that im-
plements a simple Boolean or logical function, such as IF A AND B ARE TRUE
THEN C IS TRUE (AND gate). Such devices are called gates because they control
data flow in much the same way that canal gates do. The memory cell is a device that
can store one bit of data; that is, the device can be in one of two stable states at any
time. By interconnecting large numbers of these fundamental devices, we can con-
struct a computer. We can relate this to our four basic functions as follows:
   • Data storage: Provided by memory cells.
   • Data processing: Provided by gates.


             •      Boolean                                  Binary
     Input   •        logic        Output     Input          storage        Output
             •      function                                   cell

                                              Read
             Activate                         Write
              signal

                        (a) Gate                          (b) Memory cell

     Figure 2.6 Fundamental Computer Elements
```


## PDF page 53

```text
           • Data movement: The paths among components are used to move data from
             memory to memory and from memory through gates to memory.
           • Control: The paths among components can carry control signals. For example,
             a gate will have one or two data inputs plus a control signal input that activates
             the gate. When the control signal is ON, the gate performs its function on the
             data inputs and produces a data output. Similarly, the memory cell will store
             the bit that is on its input lead when the WRITE control signal is ON and will
             place the bit that is in the cell on its output lead when the READ control sig-
             nal is ON.
              Thus, a computer consists of gates, memory cells, and interconnections among
       these elements. The gates and memory cells are, in turn, constructed of simple digi-
       tal electronic components.
              The integrated circuit exploits the fact that such components as transistors, re-
       sistors, and conductors can be fabricated from a semiconductor such as silicon. It is
       merely an extension of the solid-state art to fabricate an entire circuit in a tiny piece
       of silicon rather than assemble discrete components made from separate pieces of
       silicon into the same circuit. Many transistors can be produced at the same time on
       a single wafer of silicon. Equally important, these transistors can be connected with
       a process of metallization to form circuits.
              Figure 2.7 depicts the key concepts in an integrated circuit. A thin wafer of
       silicon is divided into a matrix of small areas, each a few millimeters square. The
       identical circuit pattern is fabricated in each area, and the wafer is broken up into
       chips. Each chip consists of many gates and/or memory cells plus a number of input
       and output attachment points. This chip is then packaged in housing that protects it
       and provides pins for attachment to devices beyond the chip. A number of these
       packages can then be interconnected on a printed circuit board to produce larger
       and more complex circuits.
              Initially, only a few gates or memory cells could be reliably manufactured and
       packaged together. These early integrated circuits are referred to as small-scale in-
       tegration (SSI). As time went on, it became possible to pack more and more com-
       ponents on the same chip. This growth in density is illustrated in Figure 2.8; it is one
       of the most remarkable technological trends ever recorded.5 This figure reflects the
       famous Moore’s law, which was propounded by Gordon Moore, cofounder of Intel,
       in 1965 [MOOR65]. Moore observed that the number of transistors that could be
       put on a single chip was doubling every year and correctly predicted that this pace
       would continue into the near future. To the surprise of many, including Moore,
       the pace continued year after year and decade after decade. The pace slowed to a
       doubling every 18 months in the 1970s but has sustained that rate ever since.
              The consequences of Moore’s law are profound:
           1. The cost of a chip has remained virtually unchanged during this period of
              rapid growth in density. This means that the cost of computer logic and mem-
              ory circuitry has fallen at a dramatic rate.


       5
        Note that the vertical axis uses a log scale. A basic review of log scales is in the math refresher document
       at the Computer Science Student Support Site at WilliamStallings.com/StudentSupport.html.
```


## PDF page 54

```text
                                         Wafer




                                                     Chip




                                                                    Gate



                       Packaged
                         chip
            Figure 2.7 Relationship among Wafer, Chip, and Gate



  2. Because logic and memory elements are placed closer together on more densely
     packed chips, the electrical path length is shortened, increasing operating speed.
  3. The computer becomes smaller, making it more convenient to place in a variety
     of environments.
  4. There is a reduction in power and cooling requirements.
  5. The interconnections on the integrated circuit are much more reliable than
     solder connections. With more circuitry on each chip, there are fewer interchip
     connections.
IBM SYSTEM/360 By 1964, IBM had a firm grip on the computer market with its
7000 series of machines. In that year, IBM announced the System/360, a new family
of computer products. Although the announcement itself was no surprise, it con-
tained some unpleasant news for current IBM customers: the 360 product line was
incompatible with older IBM machines. Thus, the transition to the 360 would be dif-
ficult for the current customer base. This was a bold step by IBM, but one IBM felt
```


## PDF page 55

```text
                                                                                              1 billion
                                                                                           transistor CPU
                                  109



                                  108



                                  107
           Transistors per chip




                                  106



                                  105



                                  104



                                  103
                                    1970   1980            1990                  2000                 2010

           Figure 2.8 Growth in CPU Transistor Count [BOHR03]


       was necessary to break out of some of the constraints of the 7000 architecture and to
       produce a system capable of evolving with the new integrated circuit technology
       [PADE81, GIFF87]. The strategy paid off both financially and technically. The 360
       was the success of the decade and cemented IBM as the overwhelmingly dominant
       computer vendor, with a market share above 70%.And, with some modifications and
       extensions, the architecture of the 360 remains to this day the architecture of IBM’s
       mainframe6 computers. Examples using this architecture can be found throughout
       this text.
              The System/360 was the industry’s first planned family of computers. The fam-
       ily covered a wide range of performance and cost. Table 2.4 indicates some of the
       key characteristics of the various models in 1965 (each member of the family is dis-
       tinguished by a model number). The models were compatible in the sense that a
       program written for one model should be capable of being executed by another
       model in the series, with only a difference in the time it takes to execute.
              The concept of a family of compatible computers was both novel and ex-
       tremely successful. A customer with modest requirements and a budget to match
       could start with the relatively inexpensive Model 30. Later, if the customer’s needs
       grew, it was possible to upgrade to a faster machine with more memory without

       6
        The term mainframe is used for the larger, most powerful computers other than supercomputers. Typical
       characteristics of a mainframe are that it supports a large database, has elaborate I/O hardware, and is
       used in a central data processing facility.
```


## PDF page 56

```text
Table 2.4 Key Characteristics of the System/360 Family

                                        Model      Model       Model       Model       Model
            Characteristic               30         40          50          65          75

 Maximum memory size (bytes)             64K        256K        256K        512K        512K
 Data rate from memory (Mbytes/sec)      0.5        0.8         2.0         8.0         16.0
 Processor cycle time ms)                1.0        0.625       0.5         0.25        0.2
 Relative speed                          1          3.5         10          21          50
 Maximum number of data channels         3          3           4           6           6
 Maximum data rate on one channel        250        400         800         1250        1250
 (Kbytes/s)



         sacrificing the investment in already-developed software. The characteristics of a
         family are as follows:
             • Similar or identical instruction set: In many cases, the exact same set of ma-
               chine instructions is supported on all members of the family. Thus, a program
               that executes on one machine will also execute on any other. In some cases, the
               lower end of the family has an instruction set that is a subset of that of the top
               end of the family. This means that programs can move up but not down.
             • Similar or identical operating system: The same basic operating system is
               available for all family members. In some cases, additional features are added
               to the higher-end members.
             • Increasing speed: The rate of instruction execution increases in going from
               lower to higher family members.
             • Increasing number of I/O ports: The number of I/O ports increases in going
               from lower to higher family members.
             • Increasing memory size: The size of main memory increases in going from
               lower to higher family members.
             • Increasing cost: At a given point in time, the cost of a system increases in going
               from lower to higher family members.
               How could such a family concept be implemented? Differences were achieved
         based on three factors: basic speed, size, and degree of simultaneity [STEV64]. For
         example, greater speed in the execution of a given instruction could be gained by
         the use of more complex circuitry in the ALU, allowing suboperations to be carried
         out in parallel. Another way of increasing speed was to increase the width of the
         data path between main memory and the CPU. On the Model 30, only 1 byte (8 bits)
         could be fetched from main memory at a time, whereas 8 bytes could be fetched at a
         time on the Model 75.
               The System/360 not only dictated the future course of IBM but also had a pro-
         found impact on the entire industry. Many of its features have become standard on
         other large computers.
         DEC PDP-8 In the same year that IBM shipped its first System/360, another
         momentous first shipment occurred: PDP-8 from Digital Equipment Corporation
```


## PDF page 57

```text
       (DEC). At a time when the average computer required an air-conditioned room, the
       PDP-8 (dubbed a minicomputer by the industry, after the miniskirt of the day) was
       small enough that it could be placed on top of a lab bench or be built into other
       equipment. It could not do everything the mainframe could, but at $16,000, it was
       cheap enough for each lab technician to have one. In contrast, the System/360 series
       of mainframe computers introduced just a few months before cost hundreds of
       thousands of dollars.
              The low cost and small size of the PDP-8 enabled another manufacturer to
       purchase a PDP-8 and integrate it into a total system for resale. These other manu-
       facturers came to be known as original equipment manufacturers (OEMs), and the
       OEM market became and remains a major segment of the computer marketplace.
              The PDP-8 was an immediate hit and made DEC’s fortune. This machine and
       other members of the PDP-8 family that followed it (see Table 2.5) achieved a pro-
       duction status formerly reserved for IBM computers, with about 50,000 machines
       sold over the next dozen years. As DEC’s official history puts it, the PDP-8 “estab-
       lished the concept of minicomputers, leading the way to a multibillion dollar indus-
       try.” It also established DEC as the number one minicomputer vendor, and, by the
       time the PDP-8 had reached the end of its useful life, DEC was the number two
       computer manufacturer, behind IBM.
              In contrast to the central-switched architecture (Figure 2.5) used by IBM on
       its 700/7000 and 360 systems, later models of the PDP-8 used a structure that is now
       virtually universal for microcomputers: the bus structure. This is illustrated in
       Figure 2.9. The PDP-8 bus, called the Omnibus, consists of 96 separate signal paths,
       used to carry control, address, and data signals. Because all system components
       share a common set of signal paths, their use must be controlled by the CPU. This ar-
       chitecture is highly flexible, allowing modules to be plugged into the bus to create
       various configurations.

       Later Generations
       Beyond the third generation there is less general agreement on defining generations
       of computers. Table 2.2 suggests that there have been a number of later generations,
       based on advances in integrated circuit technology. With the introduction of large-
       scale integration (LSI), more than 1000 components can be placed on a single inte-
       grated circuit chip. Very-large-scale integration (VLSI) achieved more than 10,000
       components per chip, while current ultra-large-scale integration (ULSI) chips can
       contain more than one million components.
             With the rapid pace of technology, the high rate of introduction of new prod-
       ucts, and the importance of software and communications as well as hardware, the
       classification by generation becomes less clear and less meaningful. It could be said
       that the commercial application of new developments resulted in a major change in
       the early 1970s and that the results of these changes are still being worked out. In
       this section, we mention two of the most important of these results.
       SEMICONDUCTOR MEMORY The first application of integrated circuit technology
       to computers was construction of the processor (the control unit and the arithmetic
       and logic unit) out of integrated circuit chips. But it was also found that this same
       technology could be used to construct memories.
```


## PDF page 58

```text
     Table 2.5 Evolution of the PDP-8 [VOEL88]

                               Cost of Processor  4K     Data Rate
                   First           12-bit Words of      from Memory        Volume
      Model       Shipped         Memory ($1000s)       (words/ M sec)   (cubic feet)   Innovations and Improvements

      PDP-8         4/65                 16.2                1.26            8.0        Automatic wire-wrapping production
      PDP-8/5       9/66                  8.79               0.08            3.2        Serial instruction implementation
      PDP-8/1       4/68                 11.6                1.34            8.0        Medium scale integrated circuits
      PDP-8/L       11/68                 7.0                1.26            2.0        Smaller cabinet
      PDP-8/E       3/71                  4.99               1.52            2.2        Omnibus
      PDP-8/M       6/72                  3.69               1.52            1.8        Half-size cabinet with fewer slots than 8/E
      PDP-8/A       1/75                  2.6                1.34            1.2        Semiconductor memory; floating-point processor
35
```


## PDF page 59

```text
      Console                                Main                I/O                 I/O
                          CPU                                               •••
     controller                             memory              module              module



                                           Omnibus
 Figure 2.9 PDP-8 Bus Structure


               In the 1950s and 1960s, most computer memory was constructed from tiny
        rings of ferromagnetic material, each about a sixteenth of an inch in diameter. These
        rings were strung up on grids of fine wires suspended on small screens inside the
        computer. Magnetized one way, a ring (called a core) represented a one; magnetized
        the other way, it stood for a zero. Magnetic-core memory was rather fast; it took as
        little as a millionth of a second to read a bit stored in memory. But it was expensive,
        bulky, and used destructive readout: The simple act of reading a core erased the data
        stored in it. It was therefore necessary to install circuits to restore the data as soon as
        it had been extracted.
               Then, in 1970, Fairchild produced the first relatively capacious semiconductor
        memory. This chip, about the size of a single core, could hold 256 bits of memory. It
        was nondestructive and much faster than core. It took only 70 billionths of a second
        to read a bit. However, the cost per bit was higher than for that of core.
               In 1974, a seminal event occurred: The price per bit of semiconductor memory
        dropped below the price per bit of core memory. Following this, there has been a con-
        tinuing and rapid decline in memory cost accompanied by a corresponding increase in
        physical memory density. This has led the way to smaller, faster machines with mem-
        ory sizes of larger and more expensive machines from just a few years earlier. Devel-
        opments in memory technology, together with developments in processor technology
        to be discussed next, changed the nature of computers in less than a decade. Although
        bulky, expensive computers remain a part of the landscape, the computer has also
        been brought out to the “end user,” with office machines and personal computers.
               Since 1970, semiconductor memory has been through 13 generations: 1K, 4K,
        16K, 64K, 256K, 1M, 4M, 16M, 64M, 256M, 1G, 4G, and, as of this writing, 16 Gbits
        on a single chip (1K = 210, 1M = 220, 1G = 230). Each generation has provided four
        times the storage density of the previous generation, accompanied by declining cost
        per bit and declining access time.
        MICROPROCESSORS Just as the density of elements on memory chips has continued
        to rise, so has the density of elements on processor chips. As time went on, more and
        more elements were placed on each chip, so that fewer and fewer chips were needed
        to construct a single computer processor.
              A breakthrough was achieved in 1971, when Intel developed its 4004. The 4004
        was the first chip to contain all of the components of a CPU on a single chip: The mi-
        croprocessor was born.
              The 4004 can add two 4-bit numbers and can multiply only by repeated addi-
        tion. By today’s standards, the 4004 is hopelessly primitive, but it marked the begin-
        ning of a continuing evolution of microprocessor capability and power.
```


## PDF page 60

```text
               This evolution can be seen most easily in the number of bits that the processor
         deals with at a time. There is no clear-cut measure of this, but perhaps the best mea-
         sure is the data bus width: the number of bits of data that can be brought into or sent
         out of the processor at a time. Another measure is the number of bits in the accu-
         mulator or in the set of general-purpose registers. Often, these measures coincide,
         but not always. For example, a number of microprocessors were developed that op-
         erate on 16-bit numbers in registers but can only read and write 8 bits at a time.
               The next major step in the evolution of the microprocessor was the introduc-
         tion in 1972 of the Intel 8008. This was the first 8-bit microprocessor and was almost
         twice as complex as the 4004.
               Neither of these steps was to have the impact of the next major event: the in-
         troduction in 1974 of the Intel 8080. This was the first general-purpose microproces-
         sor. Whereas the 4004 and the 8008 had been designed for specific applications, the
         8080 was designed to be the CPU of a general-purpose microcomputer. Like the
         8008, the 8080 is an 8-bit microprocessor. The 8080, however, is faster, has a richer
         instruction set, and has a large addressing capability.
               About the same time, 16-bit microprocessors began to be developed. How-
         ever, it was not until the end of the 1970s that powerful, general-purpose 16-bit mi-
         croprocessors appeared. One of these was the 8086. The next step in this trend
         occurred in 1981, when both Bell Labs and Hewlett-Packard developed 32-bit, sin-
         gle-chip microprocessors. Intel introduced its own 32-bit microprocessor, the 80386,
         in 1985 (Table 2.6).

Table 2.6 Evolution of Intel Microprocessors
                                      (a) 1970s Processors
                           4004         8008          8080              8086                  8088

 Introduced                1971         1972          1974               1978                 1979
 Clock speeds             108 kHz      108 kHz       2 MHz       5 MHz, 8 MHz, 10 MHz     5 MHz, 8 MHz
 Bus width                 4 bits       8 bits        8 bits            16 bits               8 bits
 Number of transistors     2,300        3,500         6,000             29,000               29,000
 Feature size (mm)          10                          6                 3                     6
 Addressable memory      640 Bytes     16 KB         64 KB              1 MB                  1 MB


                                        (b) 1980s Processors

                              80286                386TM DX            386TM SX         486TM DX CPU

 Introduced                   1982                    1985                1988               1989
 Clock speeds            6 MHz–12.5 MHz          16 MHz–33 MHz      16 MHz–33 MHz       25 MHz–50 MHz
 Bus width                   16 bits                 32 bits             16 bits            32 bits
 Number of transistors       134,000                275,000             275,000           1.2 million
 Feature size (mm)               1.5                   1                    1               0.8–1
 Addressable memory          16 MB                   4 GB                16 MB              4 GB
 Virtual memory               1 GB                   64 TB               64 TB              64 TB
 Cache                           —                     —                   —                 8 kB
```


## PDF page 61

```text
Table 2.6 Continued
                                            (c) 1990s Processors

                           486TM SX               Pentium             Pentium Pro        Pentium II

 Introduced                   1991                  1993                  1995              1997
 Clock speeds            16 MHz–33 MHz        60 MHz–166 MHz,       150 MHz–200 MHz   200 MHz–300 MHz
 Bus width                   32 bits               32 bits               64 bits           64 bits
 Number of transistors    1.185 million          3.1 million           5.5 million       7.5 million
 Feature size (mm)             1                    0.8                   0.6               0.35
 Addressable memory          4 GB                  4 GB                  64 GB             64 GB
 Virtual memory              64 TB                 64 TB                 64 TB             64 TB
 Cache                        8 kB                  8 kB             512 kB L1 and       512 kB L2
                                                                       1 MB L2


                                            (d) Recent Processors

                              Pentium III           Pentium 4           Core 2 Duo       Core 2 Quad

 Introduced                        1999                2000                2006              2008
 Clock speeds                450–660 MHz           1.3–1.8 GHz         1.06–1.2 GHz         3 GHz
 Bus sidth                      64 bits               64 bits             64 bits           64 bits
 Number of transistors        9.5 million           42 million          167 million       820 million
 Feature size (nm)                  250                   180               65                45
 Addressable memory             64 GB                 64 GB               64 GB             64 GB
 Virtual memory                    64 TB               64 TB              64 TB             64 TB
 Cache                        512 kB L2             256 kB L2            2 MB L2           6 MB L2




 2.2 DESIGNING FOR PERFORMANCE

         Year by year, the cost of computer systems continues to drop dramatically, while the
         performance and capacity of those systems continue to rise equally dramatically. At
         a local warehouse club, you can pick up a personal computer for less than $1000 that
         packs the wallop of an IBM mainframe from 10 years ago. Thus, we have virtually
         “free” computer power. And this continuing technological revolution has enabled
         the development of applications of astounding complexity and power. For example,
         desktop applications that require the great power of today’s microprocessor-based
         systems include
              • Image processing
              • Speech recognition
              • Videoconferencing
              • Multimedia authoring
              • Voice and video annotation of files
              • Simulation modeling
```


## PDF page 62

```text
       Workstation systems now support highly sophisticated engineering and scien-
tific applications, as well as simulation systems, and have the ability to support
image and video applications. In addition, businesses are relying on increasingly
powerful servers to handle transaction and database processing and to support
massive client/server networks that have replaced the huge mainframe computer
centers of yesteryear.
       What is fascinating about all this from the perspective of computer organiza-
tion and architecture is that, on the one hand, the basic building blocks for today’s
computer miracles are virtually the same as those of the IAS computer from over
50 years ago, while on the other hand, the techniques for squeezing the last iota of
performance out of the materials at hand have become increasingly sophisticated.
       This observation serves as a guiding principle for the presentation in this book.
As we progress through the various elements and components of a computer, two
objectives are pursued. First, the book explains the fundamental functionality in
each area under consideration, and second, the book explores those techniques re-
quired to achieve maximum performance. In the remainder of this section, we high-
light some of the driving factors behind the need to design for performance.


Microprocessor Speed
What gives Intel x86 processors or IBM mainframe computers such mind-boggling
power is the relentless pursuit of speed by processor chip manufacturers. The evolu-
tion of these machines continues to bear out Moore’s law, mentioned previously. So
long as this law holds, chipmakers can unleash a new generation of chips every three
years—with four times as many transistors. In memory chips, this has quadrupled
the capacity of dynamic random-access memory (DRAM), still the basic technology
for computer main memory, every three years. In microprocessors, the addition of
new circuits, and the speed boost that comes from reducing the distances between
them, has improved performance four- or fivefold every three years or so since Intel
launched its x86 family in 1978.
      But the raw speed of the microprocessor will not achieve its potential unless it
is fed a constant stream of work to do in the form of computer instructions. Any-
thing that gets in the way of that smooth flow undermines the power of the proces-
sor. Accordingly, while the chipmakers have been busy learning how to fabricate
chips of greater and greater density, the processor designers must come up with ever
more elaborate techniques for feeding the monster. Among the techniques built
into contemporary processors are the following:
   • Branch prediction: The processor looks ahead in the instruction code fetched
     from memory and predicts which branches, or groups of instructions, are likely
     to be processed next. If the processor guesses right most of the time, it can
     prefetch the correct instructions and buffer them so that the processor is kept
     busy. The more sophisticated examples of this strategy predict not just the next
     branch but multiple branches ahead. Thus, branch prediction increases the
     amount of work available for the processor to execute.
   • Data flow analysis: The processor analyzes which instructions are dependent
     on each other’s results, or data, to create an optimized schedule of instructions.
```


## PDF page 63

```text
            In fact, instructions are scheduled to be executed when ready, independent of
            the original program order. This prevents unnecessary delay.
          • Speculative execution: Using branch prediction and data flow analysis, some
            processors speculatively execute instructions ahead of their actual appearance
            in the program execution, holding the results in temporary locations. This en-
            ables the processor to keep its execution engines as busy as possible by exe-
            cuting instructions that are likely to be needed.
             These and other sophisticated techniques are made necessary by the sheer power
       of the processor. They make it possible to exploit the raw speed of the processor.

       Performance Balance
       While processor power has raced ahead at breakneck speed, other critical compo-
       nents of the computer have not kept up. The result is a need to look for performance
       balance: an adjusting of the organization and architecture to compensate for the
       mismatch among the capabilities of the various components.
              Nowhere is the problem created by such mismatches more critical than in the
       interface between processor and main memory. Consider the history depicted in
       Figure 2.10. While processor speed has grown rapidly, the speed with which data can
       be transferred between main memory and the processor has lagged badly. The inter-
       face between processor and main memory is the most crucial pathway in the entire
       computer because it is responsible for carrying a constant flow of program instruc-
       tions and data between memory chips and the processor. If memory or the pathway
       fails to keep pace with the processor’s insistent demands, the processor stalls in a
       wait state, and valuable processing time is lost.

          MHz
        3500
                                                                                 Logic
        3000

        2500

        2000

        1500

        1000
                                                                                 Memory
         500


           1992        1994        1996        1998        2000        2002
        Figure 2.10 Logic and Memory Performance Gap [BORK03]
```


## PDF page 64

```text
              There are a number of ways that a system architect can attack this problem, all
         of which are reflected in contemporary computer designs. Consider the following
         examples:
             • Increase the number of bits that are retrieved at one time by making DRAMs
               “wider” rather than “deeper” and by using wide bus data paths.
             • Change the DRAM interface to make it more efficient by including a cache7
               or other buffering scheme on the DRAM chip.
             • Reduce the frequency of memory access by incorporating increasingly com-
               plex and efficient cache structures between the processor and main memory.
               This includes the incorporation of one or more caches on the processor chip as
               well as on an off-chip cache close to the processor chip.
             • Increase the interconnect bandwidth between processors and memory by
               using higher-speed buses and by using a hierarchy of buses to buffer and struc-
               ture data flow.
              Another area of design focus is the handling of I/O devices. As computers be-
         come faster and more capable, more sophisticated applications are developed that
         support the use of peripherals with intensive I/O demands. Figure 2.11 gives some


Gigabit Ethernet

Graphics display

      Hard disk

       Ethernet

    Optical disk

        Scanner

   Laser printer

    Floppy disk

        Modem

         Mouse

      Keyboard

               101        102         103         104         105         106        107         108         109
                                                        Data rate (bps)
Figure 2.11 Typical I/O Device Data Rates`


         7
          A cache is a relatively small fast memory interposed between a larger, slower memory and the logic that
         accesses the larger memory. The cache holds recently accessed data, and is designed to speed up subse-
         quent access to the same data. Caches are discussed in Chapter 4.
```


## PDF page 65

```text
       examples of typical peripheral devices in use on personal computers and worksta-
       tions. These devices create tremendous data throughput demands. While the current
       generation of processors can handle the data pumped out by these devices, there re-
       mains the problem of getting that data moved between processor and peripheral.
       Strategies here include caching and buffering schemes plus the use of higher-speed
       interconnection buses and more elaborate structures of buses. In addition, the use of
       multiple-processor configurations can aid in satisfying I/O demands.
              The key in all this is balance. Designers constantly strive to balance the
       throughput and processing demands of the processor components, main memory,
       I/O devices, and the interconnection structures. This design must constantly be
       rethought to cope with two constantly evolving factors:
          • The rate at which performance is changing in the various technology areas
            (processor, buses, memory, peripherals) differs greatly from one type of ele-
            ment to another.
          • New applications and new peripheral devices constantly change the nature of
            the demand on the system in terms of typical instruction profile and the data
            access patterns.
             Thus, computer design is a constantly evolving art form. This book attempts to
       present the fundamentals on which this art form is based and to present a survey of
       the current state of that art.

       Improvements in Chip Organization and Architecture
       As designers wrestle with the challenge of balancing processor performance with that
       of main memory and other computer components, the need to increase processor
       speed remains. There are three approaches to achieving increased processor speed:
          • Increase the hardware speed of the processor. This increase is fundamentally
            due to shrinking the size of the logic gates on the processor chip, so that more
            gates can be packed together more tightly and to increasing the clock rate.
            With gates closer together, the propagation time for signals is significantly re-
            duced, enabling a speeding up of the processor. An increase in clock rate
            means that individual operations are executed more rapidly.
          • Increase the size and speed of caches that are interposed between the proces-
            sor and main memory. In particular, by dedicating a portion of the processor
            chip itself to the cache, cache access times drop significantly.
          • Make changes to the processor organization and architecture that increase the
            effective speed of instruction execution. Typically, this involves using paral-
            lelism in one form or another.
             Traditionally, the dominant factor in performance gains has been in increases
       in clock speed due and logic density. Figure 2.12 illustrates this trend for Intel
       processor chips. However, as clock speed and logic density increase, a number of ob-
       stacles become more significant [INTE04b]:
          • Power: As the density of logic and the clock speed on a chip increase, so does
            the power density (Watts/cm2). The difficulty of dissipating the heat generated
```


## PDF page 66

```text
                                                                                                                              Hyperthreading
                                                                                                                                  (multicore)
                                    10,000
                                                                                                             Longer pipeline,
                                                           Improvements in                                     double-speed
                                                           chip architecture                                      arithmetic

                                                           Increases in                                Full-speed
                                                           clock speed                               2-level cache
                                     1,000
Theoretical maximum performance




                                                                                                   MMX
  (million operations per second)




                                                                                              multimedia
                                                                                  Speculative extensions
                                                                                 out-of-order
                                                                                                                                       3060 MHz
                                                                                   execution
                                                                                                                                 2000 MHz
                                                                        Multiple
                                      100
                                                                     instructions
                                                                        per cycle                                    733 MHz

                                                             Internal
                                                             memory                                        300 MHz
                                                               cache
                                             Instruction                                       200 MHz
                                                pipeline
                                       10
                                                                                    66 MHz
                                                                    50 MHz
                                                                33 MHz
                                                           25 MHz
                                              16 MHz

                                        1
                                                1988          1990        1992        1994       1996        1998      2000         2002        2004

Figure 2.12 Intel Microprocessor Performance [GIBB04]




                                               on high-density, high-speed chips is becoming a serious design issue ([GIBB04],
                                               [BORK03]).
                                             • RC delay: The speed at which electrons can flow on a chip between transis-
                                               tors is limited by the resistance and capacitance of the metal wires connecting
                                               them; specifically, delay increases as the RC product increases. As compo-
                                               nents on the chip decrease in size, the wire interconnects become thinner, in-
                                               creasing resistance. Also, the wires are closer together, increasing capacitance.
                                             • Memory latency: Memory speeds lag processor speeds, as previously discussed.
                                            Thus, there will be more emphasis on organization and architectural ap-
                                      proaches to improving performance. Figure 2.12 highlights the major changes that
                                      have been made over the years to increase the parallelism and therefore the
                                      computational efficiency of processors. These techniques are discussed in later
                                      chapters of the book.
                                            Beginning in the late 1980s, and continuing for about 15 years, two main strate-
                                      gies have been used to increase performance beyond what can be achieved simply
```


## PDF page 67

```text
       by increasing clock speed. First, there has been an increase in cache capacity. There
       are now typically two or three levels of cache between the processor and main mem-
       ory. As chip density has increased, more of the cache memory has been incorporated
       on the chip, enabling faster cache access. For example, the original Pentium chip de-
       voted about 10% of on-chip area to a cache. The most recent Pentium 4 chip devotes
       about half of the chip area to caches.
              Second, the instruction execution logic within a processor has become in-
       creasingly complex to enable parallel execution of instructions within the proces-
       sor. Two noteworthy design approaches have been pipelining and superscalar. A
       pipeline works much as an assembly line in a manufacturing plant enabling differ-
       ent stages of execution of different instructions to occur at the same time along the
       pipeline. A superscalar approach in essence allows multiple pipelines within a sin-
       gle processor so that instructions that do not depend on one another can be exe-
       cuted in parallel.
              Both of these approaches are reaching a point of diminishing returns. The in-
       ternal organization of contemporary processors is exceedingly complex and is able
       to squeeze a great deal of parallelism out of the instruction stream. It seems likely
       that further significant increases in this direction will be relatively modest
       [GIBB04]. With three levels of cache on the processor chip, each level providing
       substantial capacity, it also seems that the benefits from the cache are reaching
       a limit.
              However, simply relying on increasing clock rate for increased performance
       runs into the power dissipation problem already referred to. The faster the clock
       rate, the greater the amount of power to be dissipated, and some fundamental phys-
       ical limits are being reached.
              With all of these difficulties in mind, designers have turned to a fundamentally
       new approach to improving performance: placing multiple processors on the same
       chip, with a large shared cache. The use of multiple processors on the same chip, also
       referred to as multiple cores, or multicore, provides the potential to increase perfor-
       mance without increasing the clock rate. Studies indicate that, within a processor, the
       increase in performance is roughly proportional to the square root of the increase in
       complexity [BORK03]. But if the software can support the effective use of multiple
       processors, then doubling the number of processors almost doubles performance.
       Thus, the strategy is to use two simpler processors on the chip rather than one more
       complex processor.
              In addition, with two processors, larger caches are justified. This is important
       because the power consumption of memory logic on a chip is much less than that of
       processing logic. In coming years, we can expect that most new processor chips will
       have multiple processors.


 2.3 THE EVOLUTION OF THE INTEL x86 ARCHITECTURE

       Throughout this book, we rely on many concrete examples of computer design and
       implementation to illustrate concepts and to illuminate trade-offs. Most of the time,
       the book relies on examples from two computer families: the Intel x86 and the
       ARM architecture. The current x86 offerings represent the results of decades of
```


## PDF page 68

```text
design effort on complex instruction set computers (CISCs). The x86 incorporates
the sophisticated design principles once found only on mainframes and supercom-
puters and serves as an excellent example of CISC design. An alternative approach
to processor design in the reduced instruction set computer (RISC). The ARM ar-
chitecture is used in a wide variety of embedded systems and is one of the most
powerful and best-designed RISC-based systems on the market.
      In this section and the next, we provide a brief overview of these two systems.
      In terms of market share, Intel has ranked as the number one maker of micro-
processors for non-embedded systems for decades, a position it seems unlikely to
yield. The evolution of its flagship microprocessor product serves as a good indica-
tor of the evolution of computer technology in general.
      Table 2.6 shows that evolution. Interestingly, as microprocessors have grown
faster and much more complex, Intel has actually picked up the pace. Intel used to
develop microprocessors one after another, every four years. But Intel hopes to
keep rivals at bay by trimming a year or two off this development time, and has
done so with the most recent x86 generations.
      It is worthwhile to list some of the highlights of the evolution of the Intel prod-
uct line:

   • 8080: The world’s first general-purpose microprocessor. This was an 8-bit ma-
     chine, with an 8-bit data path to memory. The 8080 was used in the first per-
     sonal computer, the Altair.
   • 8086: A far more powerful, 16-bit machine. In addition to a wider data path
     and larger registers, the 8086 sported an instruction cache, or queue, that
     prefetches a few instructions before they are executed. A variant of this
     processor, the 8088, was used in IBM’s first personal computer, securing the
     success of Intel. The 8086 is the first appearance of the x86 architecture.
   • 80286: This extension of the 8086 enabled addressing a 16-MByte memory in-
     stead of just 1 MByte.
   • 80386: Intel’s first 32-bit machine, and a major overhaul of the product. With a
     32-bit architecture, the 80386 rivaled the complexity and power of minicom-
     puters and mainframes introduced just a few years earlier. This was the first
     Intel processor to support multitasking, meaning it could run multiple pro-
     grams at the same time.
   • 80486: The 80486 introduced the use of much more sophisticated and powerful
     cache technology and sophisticated instruction pipelining. The 80486 also of-
     fered a built-in math coprocessor, offloading complex math operations from
     the main CPU.
   • Pentium: With the Pentium, Intel introduced the use of superscalar tech-
     niques, which allow multiple instructions to execute in parallel.
   • Pentium Pro: The Pentium Pro continued the move into superscalar organiza-
     tion begun with the Pentium, with aggressive use of register renaming, branch
     prediction, data flow analysis, and speculative execution.
   • Pentium II: The Pentium II incorporated Intel MMX technology, which is de-
     signed specifically to process video, audio, and graphics data efficiently.
```


## PDF page 69

```text
            • Pentium III: The Pentium III incorporates additional floating-point instruc-
              tions to support 3D graphics software.
            • Pentium 4: The Pentium 4 includes additional floating-point and other en-
              hancements for multimedia.8
            • Core: This is the first Intel x86 microprocessor with a dual core, referring to
              the implementation of two processors on a single chip.
            • Core 2: The Core 2 extends the architecture to 64 bits. The Core 2 Quad pro-
              vides four processors on a single chip.
              Over 30 years after its introduction in 1978, the x86 architecture continues to
       dominate the processor market outside of embedded systems. Although the organiza-
       tion and technology of the x86 machines has changed dramatically over the decades,
       the instruction set architecture has evolved to remain backward compatible with ear-
       lier versions. Thus, any program written on an older version of the x86 architecture can
       execute on newer versions.All changes to the instruction set architecture have involved
       additions to the instruction set, with no subtractions. The rate of change has been the
       addition of roughly one instruction per month added to the architecture over the
       30 years [ANTH08], so that there are now over 500 instructions in the instruction set.
              The x86 provides an excellent illustration of the advances in computer hard-
       ware over the past 30 years. The 1978 8086 was introduced with a clock speed of
       5 MHz and had 29,000 transistors. A quad-core Intel Core 2 introduced in 2008 op-
       erates at 3 GHz, a speedup of a factor of 600, and has 820 million transistors, about
       28,000 times as many as the 8086. Yet the Core 2 is in only a slightly larger package
       than the 8086 and has a comparable cost.


 2.4 EMBEDDED SYSTEMS AND THE ARM

       The ARM architecture refers to a processor architecture that has evolved from
       RISC design principles and is used in embedded systems. Chapter 13 examines
       RISC design principles in detail. In this section, we give a brief overview of the con-
       cept of embedded systems, and then look at the evolution of the ARM.

       Embedded Systems
       The term embedded system refers to the use of electronics and software within a
       product, as opposed to a general-purpose computer, such as a laptop or desktop sys-
       tem. The following is a good general definition:9


           Embedded system. A combination of computer hardware and software, and perhaps
           additional mechanical or other parts, designed to perform a dedicated function. In many
           cases, embedded systems are part of a larger system or product, as in the case of an
           antilock braking system in a car.



       8
       With the Pentium 4, Intel switched from Roman numerals to Arabic numerals for model numbers.
       9
       Michael Barr, Embedded Systems Glossary. Netrino Technical Library. http://www.netrino.com/Publications/
       Glossary/index.php
```


## PDF page 70

```text
     Table 2.7 Examples of Embedded Systems and Their Markets [NOER05]

      Market                 Embedded Device

                             Ignition system
      Automotive             Engine control
                             Brake system
                             Digital and analog televisions
                             Set-top boxes (DVDs, VCRs, Cable boxes)
                             Personal digital assistants (PDAs)
                             Kitchen appliances (refrigerators, toasters, microwave ovens)
      Consumer electronics   Automobiles
                             Toys/games
                             Telephones/cell phones/pagers
                             Cameras
                             Global positioning systems
                             Robotics and controls systems for manufacturing
      Industrial control
                             Sensors
                             Infusion pumps
                             Dialysis machines
      Medical
                             Prosthetic devices
                             Cardiac monitors
                             Fax machine
                             Photocopier
      Office automation      Printers
                             Monitors
                             Scanners



      Embedded systems far outnumber general-purpose computer systems, encom-
passing a broad range of applications (Table 2.7). These systems have widely varying
requirements and constraints, such as the following [GRIM05]:
   • Small to large systems, implying very different cost constraints, thus different
     needs for optimization and reuse
   • Relaxed to very strict requirements and combinations of different quality re-
     quirements, for example, with respect to safety, reliability, real-time, flexibility,
     and legislation
   • Short to long life times
   • Different environmental conditions in terms of, for example, radiation, vibra-
     tions, and humidity
   • Different application characteristics resulting in static versus dynamic loads, slow
     to fast speed, compute versus interface intensive tasks, and/or combinations
     thereof
   • Different models of computation ranging from discrete-event systems to those
     involving continuous time dynamics (usually referred to as hybrid systems)
      Often, embedded systems are tightly coupled to their environment. This can
give rise to real-time constraints imposed by the need to interact with the envi-
ronment. Constraints, such as required speeds of motion, required precision of
measurement, and required time durations, dictate the timing of software operations.
```


## PDF page 71

```text
                                        Software                Auxiliary
                                                                 systems
                               FPGA/               Memory        (power,
                                ASIC                            cooling)


                           Human                                   Diagnostic
                                                   Processor
                          interface                                   port


                            A/D                                       D/A
                         conversion                                conversion
                                            Electromechanical
                                            backup and safety


                          Sensors                                  Actuators

                                                 External
                                               environment
                      Figure 2.13     Possible Organization of an Embedded
                      System

       If multiple activities must be managed simultaneously, this imposes more complex
       real-time constraints.
             Figure 2.13, based on [KOOP96], shows in general terms an embedded system
       organization. In addition to the processor and memory, there are a number of ele-
       ments that differ from the typical desktop or laptop computer:
          • There may be a variety of interfaces that enable the system to measure, ma-
            nipulate, and otherwise interact with the external environment.
          • The human interface may be as simple as a flashing light or as complicated as
            real-time robotic vision.
          • The diagnostic port may be used for diagnosing the system that is being
            controlled—not just for diagnosing the computer.
          • Special-purpose field programmable (FPGA), application specific (ASIC), or
            even nondigital hardware may be used to increase performance or safety.
          • Software often has a fixed function and is specific to the application.

       ARM Evolution
       ARM is a family of RISC-based microprocessors and microcontrollers designed by
       ARM Inc., Cambridge, England. The company doesn’t make processors but instead
       designs microprocessor and multicore architectures and licenses them to manufac-
       turers. ARM chips are high-speed processors that are known for their small die size
       and low power requirements. They are widely used in PDAs and other handheld de-
       vices, including games and phones as well as a large variety of consumer products.
       ARM chips are the processors in Apple’s popular iPod and iPhone devices. ARM is
       probably the most widely used embedded processor architecture and indeed the
       most widely used processor architecture of any kind in the world.
             The origins of ARM technology can be traced back to the British-based Acorn
       Computers company. In the early 1980s, Acorn was awarded a contract by the
```


## PDF page 72

```text
Table 2.8 ARM Evolution

                                                                                       Typical MIPS
 Family                      Notable Features                          Cache             @ MHz

 ARM1          32-bit RISC                                         None
 ARM2          Multiply and swap instructions; Integrated          None             7 MIPS @ 12 MHz
               memory management unit, graphics and
               I/O processor
 ARM3          First use of processor cache                        4 KB unified     12 MIPS @ 25 MHz
 ARM6          First to support 32-bit addresses; floating-point   4 KB unified     28 MIPS @ 33 MHz
               unit
 ARM7          Integrated SoC                                      8 KB unified     60 MIPS @ 60 MHz
 ARM8          5-stage pipeline; static branch prediction          8 KB unified     84 MIPS @ 72 MHz
 ARM9                                                              16 KB/16 KB      300 MIPS @ 300 MHz
 ARM9E         Enhanced DSP instructions                           16 KB/16 KB      220 MIPS @ 200 MHz
 ARM10E        6-stage pipeline                                    32 KB/32 KB
 ARM11         9-stage pipeline                                    Variable         740 MIPS @ 665 MHz
 Cortex        13-stage superscalar pipeline                       Variable         2000 MIPS @ 1 GHz
 XScale        Applications processor; 7-stage pipeline            32 KB/32 KB L1   1000 MIPS @ 1.25 GHz
                                                                   512 KB L2


          DSP = digital signal processor
          SoC = system on a chip


          British Broadcasting Corporation (BBC) to develop a new microcomputer architec-
          ture for the BBC Computer Literacy Project. The success of this contract enabled
          Acorn to go on to develop the first commercial RISC processor, the Acorn RISC
          Machine (ARM). The first version, ARM1, became operational in 1985 and was
          used for internal research and development as well as being used as a coprocessor in
          the BBC machine. Also in 1985, Acorn released the ARM2, which had greater func-
          tionality and speed within the same physical space. Further improvements were
          achieved with the release in 1989 of the ARM3.
                 Throughout this period, Acorn used the company VLSI Technology to do the
          actual fabrication of the processor chips. VLSI was licensed to market the chip on its
          own and had some success in getting other companies to use the ARM in their prod-
          ucts, particularly as an embedded processor.
                 The ARM design matched a growing commercial need for a high-performance,
          low-power-consumption, small-size and low-cost processor for embedded applica-
          tions. But further development was beyond the scope of Acorns capabilities.
          Accordingly, a new company was organized, with Acorn, VLSI, and Apple Com-
          puter as founding partners, known as ARM Ltd. The Acorn RISC Machine became
          the Advanced RISC Machine.10 The new company’s first offering, an improvement
          on the ARM3, was designated ARM6. Subsequently, the company has introduced a
          number of new families, with increasing functionality and performance. Table 2.8

          10
           The company dropped the designation Advanced RISC Machine in the late 1990s. It is now simply
          known as the ARM architecture.
```


## PDF page 73

```text
       shows some characteristics of the various ARM architecture families. The numbers
       in this table are only approximate guides; actual values vary widely for different im-
       plementations.
             According to the ARM Web site arm.com, ARM processors are designed to
       meet the needs of three system categories:
          • Embedded real-time systems: Systems for storage, automotive body and
            power-train, industrial, and networking applications
          • Application platforms: Devices running open operating systems including
            Linux, Palm OS, Symbian OS, and Windows CE in wireless, consumer enter-
            tainment and digital imaging applications
          • Secure applications: Smart cards, SIM cards, and payment terminals


 2.5 PERFORMANCE ASSESSMENT

       In evaluating processor hardware and setting requirements for new systems, perfor-
       mance is one of the key parameters to consider, along with cost, size, security, relia-
       bility, and, in some cases power consumption.
              It is difficult to make meaningful performance comparisons among different
       processors, even among processors in the same family. Raw speed is far less impor-
       tant than how a processor performs when executing a given application. Unfortu-
       nately, application performance depends not just on the raw speed of the processor,
       but on the instruction set, choice of implementation language, efficiency of the com-
       piler, and skill of the programming done to implement the application.
              We begin this section with a look at some traditional measures of processor
       speed. Then we examine the most common approach to assessing processor and
       computer system performance. We follow this with a discussion of how to average
       results from multiple tests. Finally, we look at the insights produced by considering
       Amdahl’s law.

       Clock Speed and Instructions per Second
       THE SYSTEM CLOCK Operations performed by a processor, such as fetching an in-
       struction, decoding the instruction, performing an arithmetic operation, and so on,
       are governed by a system clock. Typically, all operations begin with the pulse of the
       clock. Thus, at the most fundamental level, the speed of a processor is dictated by the
       pulse frequency produced by the clock, measured in cycles per second, or Hertz (Hz).
              Typically, clock signals are generated by a quartz crystal, which generates a con-
       stant signal wave while power is applied. This wave is converted into a digital voltage
       pulse stream that is provided in a constant flow to the processor circuitry (Figure
       2.14). For example, a 1-GHz processor receives 1 billion pulses per second. The rate of
       pulses is known as the clock rate, or clock speed. One increment, or pulse, of the clock
       is referred to as a clock cycle, or a clock tick.The time between pulses is the cycle time.
              The clock rate is not arbitrary, but must be appropriate for the physical layout
       of the processor. Actions in the processor require signals to be sent from one
       processor element to another. When a signal is placed on a line inside the processor,
```


## PDF page 74

```text
              q
            cr ua
              ys rtz
                ta
                   l




                                                      an
                                                  co  d al
                                                    nv igi og t
                                                      er tal o
                                                        sio
                                                            n



    From Computer Desktop Encyclopedia,
    1998, The Computer Language Co.




    Figure 2.14 System Clock


it takes some finite amount of time for the voltage levels to settle down so that an
accurate value (1 or 0) is available. Furthermore, depending on the physical layout
of the processor circuits, some signals may change more rapidly than others. Thus,
operations must be synchronized and paced so that the proper electrical signal
(voltage) values are available for each operation.
       The execution of an instruction involves a number of discrete steps, such as
fetching the instruction from memory, decoding the various portions of the instruc-
tion, loading and storing data, and performing arithmetic and logical operations.
Thus, most instructions on most processors require multiple clock cycles to com-
plete. Some instructions may take only a few cycles, while others require dozens. In
addition, when pipelining is used, multiple instructions are being executed simulta-
neously. Thus, a straight comparison of clock speeds on different processors does not
tell the whole story about performance.
INSTRUCTION EXECUTION RATE A processor is driven by a clock with a constant
frequency f or, equivalently, a constant cycle time t, where t = 1/f. Define the in-
struction count, Ic, for a program as the number of machine instructions executed
for that program until it runs to completion or for some defined time interval. Note
that this is the number of instruction executions, not the number of instructions in
the object code of the program. An important parameter is the average cycles per
instruction CPI for a program. If all instructions required the same number of clock
cycles, then CPI would be a constant value for a processor. However, on any give
processor, the number of clock cycles required varies for different types of instruc-
tions, such as load, store, branch, and so on. Let CPIi be the number of cycles re-
quired for instruction type i. and Ii be the number of executed instructions of type i
for a given program. Then we can calculate an overall CPI as follows:
                                                       n
                                                a i = 1 (CPIi * Ii)
                                          CPI =                                           (2.1)
                                                          Ic
```


## PDF page 75

```text
             Table 2.9 Performance Factors and System Attributes

                                                 Ic            p         m              k          T

               Instruction set architecture      X             X
               Compiler technology               X             X             X
               Processor implementation                        X                                   X
               Cache and memory hierarchy                                               X          X


            The processor time T needed to execute a given program can be expressed as
                                        T = Ic * CPI * t
             We can refine this formulation by recognizing that during the execution of an
       instruction, part of the work is done by the processor, and part of the time a word is
       being transferred to or from memory. In this latter case, the time to transfer depends
       on the memory cycle time, which may be greater than the processor cycle time. We
       can rewrite the preceding equation as
                                  T = Ic * 3p + (m * k)4 * t
       where p is the number of processor cycles needed to decode and execute the instruc-
       tion, m is the number of memory references needed, and k is the ratio between mem-
       ory cycle time and processor cycle time. The five performance factors in the preceding
       equation (Ic, p, m, k, t) are influenced by four system attributes: the design of the in-
       struction set (known as instruction set architecture), compiler technology (how effec-
       tive the compiler is in producing an efficient machine language program from a
       high-level language program), processor implementation, and cache and memory hi-
       erarchy. Table 2.9, based on [HWAN93], is a matrix in which one dimension shows the
       five performance factors and the other dimension shows the four system attributes.
       An X in a cell indicates a system attribute that affects a performance factor.
             A common measure of performance for a processor is the rate at which in-
       structions are executed, expressed as millions of instructions per second (MIPS), re-
       ferred to as the MIPS rate. We can express the MIPS rate in terms of the clock rate
       and CPI as follows:
                                                      Ic                 f
                                  MIPS rate =                  =                                       (2.2)
                                                 T * 10    6
                                                                   CPI * 106
             For example, consider the execution of a program which results in the execu-
       tion of 2 million instructions on a 400-MHz processor. The program consists of four
       major types of instructions. The instruction mix and the CPI for each instruction
       type are given below based on the result of a program trace experiment:

                              Instruction Type                     CPI           Instruction Mix

                   Arithmetic and logic                             1                 60%
                   Load/store with cache hit                        2                 18%
                   Branch                                           4                 12%
                   Memory reference with cache miss                 8                 10%
```


## PDF page 76

```text
      The average CPI when the program is executed on a uniprocessor with the
above trace results is CPI = 0.6 + (2 * 0.18) + (4 * 0.12) + (8 * 0.1) = 2.24.
The corresponding MIPS rate is (400 * 106)兾 (2.24 * 106) L 178.
      Another common performance measure deals only with floating-point in-
structions. These are common in many scientific and game applications. Floating-
point performance is expressed as millions of floating-point operations per second
(MFLOPS), defined as follows:
                       Number of executed floating-point operations in a program
   MFLOPS rate =
                                           Execution time * 106

Benchmarks
Measures such as MIPS and MFLOPS have proven inadequate to evaluating the
performance of processors. Because of differences in instruction sets, the instruction
execution rate is not a valid means of comparing the performance of different archi-
tectures. For example, consider this high-level language statement:

            A = B + C        /* assume all quantities in main memory */

      With a traditional instruction set architecture, referred to as a complex instruction
set computer (CISC), this instruction can be compiled into one processor instruction:

            add      mem(B), mem(C), mem (A)

      On a typical RISC machine, the compilation would look something like this:

            load     mem(B), reg(1);
            load     mem(C), reg(2);
            add      reg(1), reg(2), reg(3);
            store    reg(3), mem (A)

      Because of the nature of the RISC architecture (discussed in Chapter 13),
both machines may execute the original high-level language instruction in about the
same time. If this example is representative of the two machines, then if the CISC
machine is rated at 1 MIPS, the RISC machine would be rated at 4 MIPS. But both
do the same amount of high-level language work in the same amount of time.
      Further, the performance of a given processor on a given program may not be
useful in determining how that processor will perform on a very different type of ap-
plication. Accordingly, beginning in the late 1980s and early 1990s, industry and aca-
demic interest shifted to measuring the performance of systems using a set of
benchmark programs. The same set of programs can be run on different machines
and the execution times compared.
      [WEIC90] lists the following as desirable characteristics of a benchmark
program:
  1. It is written in a high-level language, making it portable across different machines.
  2. It is representative of a particular kind of programming style, such as systems
     programming, numerical programming, or commercial programming.
```


## PDF page 77

```text
         3. It can be measured easily.
         4. It has wide distribution.

       SPEC BENCHMARKS The common need in industry and academic and research
       communities for generally accepted computer performance measurements has led to
       the development of standardized benchmark suites. A benchmark suite is a collection
       of programs, defined in a high-level language, that together attempt to provide a rep-
       resentative test of a computer in a particular application or system programming area.
       The best known such collection of benchmark suites is defined and maintained by the
       System Performance Evaluation Corporation (SPEC), an industry consortium. SPEC
       performance measurements are widely used for comparison and research purposes.
             The best known of the SPEC benchmark suites is SPEC CPU2006.This is the in-
       dustry standard suite for processor-intensive applications. That is, SPEC CPU2006 is
       appropriate for measuring performance for applications that spend most of their time
       doing computation rather than I/O. The CPU2006 suite is based on existing applica-
       tions that have already been ported to a wide variety of platforms by SPEC industry
       members. It consists of 17 floating-point programs written in C, C, and Fortran;
       and 12 integer programs written in C and C.The suite contains over 3 million lines
       of code. This is the fifth generation of processor-intensive suites from SPEC, replacing
       SPEC CPU2000, SPEC CPU95, SPEC CPU92, and SPEC CPU89 [HENN07].
             Other SPEC suites include the following:
          • SPECjvm98: Intended to evaluate performance of the combined hardware
            and software aspects of the Java Virtual Machine (JVM) client platform
          • SPECjbb2000 (Java Business Benchmark): A benchmark for evaluating
            server-side Java-based electronic commerce applications
          • SPECweb99: Evaluates the performance of World Wide Web (WWW) servers
          • SPECmail2001: Designed to measure a system’s performance acting as a mail
            server

       AVERAGING RESULTS To obtain a reliable comparison of the performance of vari-
       ous computers, it is preferable to run a number of different benchmark programs on
       each machine and then average the results. For example, if m different benchmark
       program, then a simple arithmetic mean can be calculated as follows:
                                                   1 m
                                           RA =          Ri                               (2.3)
                                                   m ia
                                                      =1

       where Ri is the high-level language instruction execution rate for the ith benchmark
       program.
            An alternative is to take the harmonic mean:
                                                      m
                                            RH =     m                                    (2.4)
                                                        1
                                                    aR
                                                    i=1   i

            Ultimately, the user is concerned with the execution time of a system, not its
       execution rate. If we take arithmetic mean of the instruction rates of various bench-
       mark programs, we get a result that is proportional to the sum of the inverses of
```


## PDF page 78

```text
  execution times. But this is not inversely proportional to the sum of execution times.
  In other words, the arithmetic mean of the instruction rate does not cleanly relate to
  execution time. On the other hand, the harmonic mean instruction rate is the in-
  verse of the average execution time.
         SPEC benchmarks do not concern themselves with instruction execution
  rates. Rather, two fundamental metrics are of interest: a speed metric and a rate met-
  ric. The speed metric measures the ability of a computer to complete a single task.
  SPEC defines a base runtime for each benchmark program using a reference
  machine. Results for a system under test are reported as the ratio of the reference
  run time to the system run time. The ratio is calculated as follows:
                                                Trefi
                                         ri =                                         (2.5)
                                                Tsuti
  where Trefi is the execution time of benchmark program i on the reference system
  and Tsuti is the execution time of benchmark program i on the system under test.
        As an example of the calculation and reporting, consider the Sun Blade 6250,
  which consists of two chips with four cores, or processors, per chip. One of the SPEC
  CPU2006 integer benchmark is 464.h264ref. This is a reference implementation of
  H.264/AVC (Advanced Video Coding), the latest state-of-the-art video compres-
  sion standard. The Sun system executes this program in 934 seconds. The reference
  implementation requires 22,135 seconds. The ratio is calculated as: 22136/934  23.7.
        Because the time for the system under test is in the denominator, the larger
  the ratio, the higher the speed. An overall performance measure for the system
  under test is calculated by averaging the values for the ratios for all 12 integer
  benchmarks. SPEC specifies the use of a geometric mean, defined as follows:
                                                 n      1/n
                                       rG = a q ri b                                  (2.6)
                                                i=1

  where ri is the ratio for the ith benchmark program. For the Sun Blade 6250, the
  SPEC integer speed ratios were reported as follows:

    Benchmark                  Ratio                   Benchmark              Ratio
    400.perlbench               17.5                   458.sjeng               17.0
    401.bzip2                   14.0                   462.libquantum          31.3
    403.gcc                     13.7                   464.h264ref             23.7
    429.mcf                     17.6                   471.omnetpp             9.23
    445.gobmk                   14.7                   473.astar               10.9
    456.hmmer                   18.6                   483.xalancbmk           14.7

        The speed metric is calculated by taking the twelfth root of the product of the
  ratios:
(17.5 * 14 * 13.7 * 17.6 * 14.7 * 18.6 * 17 * 31.3 * 23.7 * 9.23 * 10.9 * 14.7)1兾12 = 18.5

        The rate metric measures the throughput or rate of a machine carrying out a
  number of tasks. For the rate metrics, multiple copies of the benchmarks are run si-
  multaneously. Typically, the number of copies is the same as the number of proces-
  sors on the machine. Again, a ratio is used to report results, although the calculation
```


## PDF page 79

```text
       is more complex. The ratio is calculated as follows:
                                                  N * Trefi
                                           ri =                                           (2.7)
                                                    Tsuti
       where Trefi is the reference execution time for benchmark i, N is the number of
       copies of the program that are run simultaneously, and Tsuti is the elapsed time from
       the start of the execution of the program on all N processors of the system under
       test until the completion of all the copies of the program. Again, a geometric mean
       is calculated to determine the overall performance measure.
              SPEC chose to use a geometric mean because it is the most appropriate for
       normalized numbers, such as ratios. [FLEM86] demonstrates that the geometric
       mean has the property of performance relationships consistently maintained re-
       gardless of the computer that is used as the basis for normalization.

       Amdahl’s Law
       When considering system performance, computer system designers look for ways to
       improve performance by improvement in technology or change in design. Examples
       include the use of parallel processors, the use of a memory cache hierarchy, and
       speedup in memory access time and I/O transfer rate due to technology improve-
       ments. In all of these cases, it is important to note that a speedup in one aspect of the
       technology or design does not result in a corresponding improvement in perfor-
       mance. This limitation is succinctly expressed by Amdahl’s law.
             Amdahl’s law was first proposed by Gene Amdahl in [AMDA67] and deals
       with the potential speedup of a program using multiple processors compared to a
       single processor. Consider a program running on a single processor such that a frac-
       tion (1 - f) of the execution time involves code that is inherently serial and a frac-
       tion f that involves code that is infinitely parallelizable with no scheduling overhead.
       Let T be the total execution time of the program using a single processor. Then the
       speedup using a parallel processor with N processors that fully exploits the parallel
       portion of the program is as follows:
                            time to execute program on a single processor
              Speedup =
                          time to execute program on N parallel processors
                          T(1 - f) + Tf            1
                        =                  =
                                       Tf               f
                          T(1 - f) +         (1 - f) +
                                       N                N
            Two important conclusions can be drawn:
         1. When f is small, the use of parallel processors has little effect.
         2. As N approaches infinity, speedup is bound by 1/(1 - f), so that there are
            diminishing returns for using more processors.
            These conclusions are too pessimistic, an assertion first put forward in
       [GUST88]. For example, a server can maintain multiple threads or multiple tasks to
       handle multiple clients and execute the threads or tasks in parallel up to the limit of
       the number of processors. Many database applications involve computations on
       massive amounts of data that can be split up into multiple parallel tasks. Nevertheless,
```


## PDF page 80

```text
   Amdahl’s law illustrates the problems facing industry in the development of multi-
   core machines with an ever-growing number of cores: The software that runs on
   such machines must be adapted to a highly parallel execution environment to ex-
   ploit the power of parallel processing.
         Amdahl’s law can be generalized to evaluate any design or technical improve-
   ment in a computer system. Consider any enhancement to a feature of a system that
   results in a speedup. The speedup can be expressed as
             Performance after enhancement         Execution time before enhancement
 Speedup =                                      =
            Performance before enhancement          Execution time after enhancement
                                                                                   (2.8)
         Suppose that a feature of the system is used during execution a fraction of the
   time f, before enhancement, and that the speedup of that feature after enhancement
   is SUf. Then the overall speedup of the system is
                                                   1
                             Speedup =
                                                          f
                                           (1 - f) +
                                                         SUf
   For example, suppose that a task makes extensive use of floating-point operations,
   with 40% of the time is consumed by floating-point operations. With a new hard-
   ware design, the floating-point module is speeded up by a factor of K. Then the
   overall speedup is:
                                                   1
                                Speedup =
                                                       0.4
                                              0.6 +
                                                       K
   Thus, independent of K, the maximum speedup is 1.67.


2.6 RECOMMENDED READING AND WEB SITES

   A description of the IBM 7000 series can be found in [BELL71]. There is good coverage of the
   IBM 360 in [SIEW82] and of the PDP-8 and other DEC machines in [BELL78a]. These three
   books also contain numerous detailed examples of other computers spanning the history of
   computers through the early 1980s. A more recent book that includes an excellent set of case
   studies of historical machines is [BLAA97]. A good history of the microprocessor is [BETK97].
          [OLUK96], [HAMM97], and [SAKA02] discuss the motivation for multiple processors
   on a single chip.
          [BREY09] provides a good survey of the Intel microprocessor line. The Intel docu-
   mentation itself is also good [INTE08].
          The most thorough documentation available for the ARM architecture is [SEAL00].11
   [FURB00] is another excellent source of information. [SMIT08] is an interesting comparison
   of the ARM and x86 approaches to embedding processors in mobile wireless devices.
          For interesting discussions of Moore’s law and its consequences, see [HUTC96],
   [SCHA97], and [BOHR98].
          [HENN06] provides a detailed description of each of the benchmarks in CPU2006.
   [SMIT88] discusses the relative merits of arithmetic, harmonic, and geometric means.

   11
     Known in the ARM community as the “ARM ARM.”
```


## PDF page 81

```text
        BELL71 Bell, C., and Newell, A. Computer Structures: Readings and Examples. New
            York: McGraw-Hill, 1971.
        BELL78A Bell, C.; Mudge, J.; and McNamara, J. Computer Engineering: A DEC View of
            Hardware Systems Design. Bedford, MA: Digital Press, 1978.
        BETK97 Betker, M.; Fernando, J.; and Whalen, S. “The History of the Microprocessor.”
            Bell Labs Technical Journal, Autumn 1997.
        BLAA97 Blaauw, G., and Brooks, F. Computer Architecture: Concepts and Evolution.
            Reading, MA: Addison-Wesley, 1997.
        BOHR98 Bohr, M. “Silicon Trends and Limits for Advanced Microprocessors.”
            Communications of the ACM, March 1998.
        BREY09 Brey, B. The Intel Microprocessors: 8086/8066, 80186/80188, 80286, 80386,
            80486, Pentium, Pentium Pro Processor, Pentium II, Pentium III, Pentium 4 and
            Core2 with 64-bit Extensions. Upper Saddle River, NJ: Prentice Hall, 2009.
        FURB00 Furber, S. ARM System-On-Chip Architecture. Reading, MA: Addison-Wesley,
            2000.
        HAMM97 Hammond, L.; Nayfay, B.; and Olukotun, K. “A Single-Chip Multiprocessor.”
            Computer, September 1997.
        HENN06 Henning, J. “SPEC CPU2006 Benchmark Descriptions.” Computer Architec-
            ture News, September 2006.
        HUTC96 Hutcheson, G., and Hutcheson, J. “Technology and Economics in the Semicon-
            ductor Industry.” Scientific American, January 1996.
        INTE08 Intel Corp. Intel ® 64 and IA-32 Intel Architectures Software Developer’s Man-
            ual (3 volumes). Denver, CO, 2008. intel.com/products/processor/manuals
        OLUK96 Olukotun, K., et al. “The Case for a Single-Chip Multiprocessor.” Proceedings,
            Seventh International Conference on Architectural Support for Programming Lan-
            guages and Operating Systems, 1996.
        SAKA02 Sakai, S. “CMP on SoC: Architect’s View.” Proceedings. 15th International
            Symposium on System Synthesis, 2002.
        SCHA97 Schaller, R.“Moore’s Law: Past, Present, and Future.” IEEE Spectrum, June 1997.
        SEAL00 Seal, D., ed. ARM Architecture Reference Manual. Reading, MA: Addison-
            Wesley, 2000.
        SIEW82 Siewiorek, D.; Bell, C.; and Newell, A. Computer Structures: Principles and Ex-
            amples. New York: McGraw-Hill, 1982.
        SMIT88 Smith, J. “Characterizing Computer Performance with a Single Number.”
            Communications of the ACM, October 1988.
        SMIT08 Smith, B. “ARM and Intel Battle over the Mobile Chip’s Future.” Computer,
            May 2008.




         Recommended Web sites:
         • Intel Developer’s Page: Intel’s Web page for developers; provides a starting point for
           accessing Pentium information. Also includes the Intel Technology Journal.
         • ARM: Home page of ARM Limited, developer of the ARM architecture. Includes
           technical documentation.
```


## PDF page 82

```text
            • Standard Performance Evaluation Corporation: SPEC is a widely recognized or-
              ganization in the computer industry for its development of standardized benchmarks
              used to measure and compare performance of different computer systems.
            • Top500 Supercomputer Site: Provides brief description of architecture and organi-
              zation of current supercomputer products, plus comparisons.
            • Charles Babbage Institute: Provides links to a number of Web sites dealing with the
              history of computers.


 2.7 KEY TERMS, REVIEW QUESTIONS, AND PROBLEMS

Key Terms

 accumulator (AC)                    instruction cycle                   opcode
 Amdahl’s law                        instruction register (IR)           original equipment manufac-
 arithmetic and logic unit (ALU)     instruction set                        turer (OEM)
 benchmark                           integrated circuit (IC)             program control unit
 chip                                main memory                         program counter (PC)
 data channel                        memory address register             SPEC
 embedded system                        (MAR)                            stored program computer
 execute cycle                       memory buffer register (MBR)        upward compatible
 fetch cycle                         microprocessor                      von Neumann machine
 input-output (I/O)                  multicore                           wafer
 instruction buffer register (IBR)   multiplexor                         word


        Review Questions
          2.1.   What is a stored program computer?
          2.2.   What are the four main components of any general-purpose computer?
          2.3.   At the integrated circuit level, what are the three principal constituents of a computer
                 system?
          2.4.   Explain Moore’s law.
          2.5.   List and explain the key characteristics of a computer family.
          2.6.   What is the key distinguishing feature of a microprocessor?

        Problems
          2.1.   Let A = A(1), A(2), . . . , A(1000) and B = B(1), B(2), . . . , B(1000) be two vectors
                 (one-dimensional arrays) comprising 1000 numbers each that are to be added to form
                 an array C such that C(I) = A(I) + B(I) for I = 1, 2, . . . , 1000. Using the IAS in-
                 struction set, write a program for this problem. Ignore the fact that the IAS was de-
                 signed to have only 1000 words of storage.
          2.2.   a. On the IAS, what would the machine code instruction look like to load the con-
                     tents of memory address 2?
                 b. How many trips to memory does the CPU need to make to complete this instruc-
                     tion during the instruction cycle?
          2.3.   On the IAS, describe in English the process that the CPU must undertake to read a
                 value from memory and to write a value to memory in terms of what is put into the
                 MAR, MBR, address bus, data bus, and control bus.
```


## PDF page 83

```text
        2.4.   Given the memory contents of the IAS computer shown below,
                                           Address           Contents
                                           08A               010FA210FB
                                           08B               010FA0F08D
                                           08C               020FA210FB

               show the assembly language code for the program, starting at address 08A. Explain
               what this program does.
        2.5.   In Figure 2.3, indicate the width, in bits, of each data path (e.g., between AC and ALU).
        2.6.   In the IBM 360 Models 65 and 75, addresses are staggered in two separate main mem-
               ory units (e.g., all even-numbered words in one unit and all odd-numbered words in
               another). What might be the purpose of this technique?
        2.7.   With reference to Table 2.4, we see that the relative performance of the IBM 360
               Model 75 is 50 times that of the 360 Model 30, yet the instruction cycle time is only 5
               times as fast. How do you account for this discrepancy?
        2.8.   While browsing at Billy Bob’s computer store, you overhear a customer asking Billy
               Bob what is the fastest computer in the store that he can buy. Billy Bob replies,“You’re
               looking at our Macintoshes. The fastest Mac we have runs at a clock speed of 1.2 giga-
               hertz. If you really want the fastest machine, you should buy our 2.4-gigahertz Intel
               Pentium IV instead.” Is Billy Bob correct? What would you say to help this customer?
        2.9.   The ENIAC was a decimal machine, where a register was represented by a ring of 10
               vacuum tubes. At any time, only one vacuum tube was in the ON state, representing
               one of the 10 digits. Assuming that ENIAC had the capability to have multiple vacuum
               tubes in the ON and OFF state simultaneously, why is this representation “wasteful”
               and what range of integer values could we represent using the 10 vacuum tubes?
       2.10.   A benchmark program is run on a 40 MHz processor.The executed program consists of
               100,000 instruction executions, with the following instruction mix and clock cycle count:

                      Instruction Type         Instruction Count        Cycles per Instruction
                      Integer arithmetic             45000                         1
                      Data transfer                  32000                         2
                      Floating point                 15000                         2
                      Control transfer                8000                         2
               Determine the effective CPI, MIPS rate, and execution time for this program.
       2.11.   Consider two different machines, with two different instruction sets, both of which
               have a clock rate of 200 MHz. The following measurements are recorded on the two
               machines running a given set of benchmark programs:

                                                   Instruction Count
                   Instruction Type                    (millions)          Cycles per Instruction
                   Machine A
                    Arithmetic and logic                 8                             1
                    Load and store                       4                             3
                    Branch                               2                             4
                    Others                               4                             3
                   Machine A
                    Arithmetic and logic                10                             1
                    Load and store                       8                             2
                    Branch                               2                             4
                    Others                               4                             3
```


## PDF page 84

```text
        a. Determine the effective CPI, MIPS rate, and execution time for each machine.
        b. Comment on the results.
2.12.   Early examples of CISC and RISC design are the VAX 11/780 and the IBM RS/6000,
        respectively. Using a typical benchmark program, the following machine characteris-
        tics result:


                 Processor         Clock Frequency        Performance         CPU Time
                 VAX 11/780             5 MHz                1 MIPS           12 x seconds
                 IBM RS/6000           25 MHz               18 MIPS            x seconds

        The final column shows that the VAX required 12 times longer than the IBM mea-
        sured in CPU time.
        a. What is the relative size of the instruction count of the machine code for this
           benchmark program running on the two machines?
        b. What are the CPI values for the two machines?
2.13.   Four benchmark programs are executed on three computers with the following results:


                                     Computer A          Computer B     Computer C
                     Program 1              1                 10                20
                     Program 2           1000                100                20
                     Program 3            500               1000                50
                     Program 4            100                800               100

        The table shows the execution time in seconds, with 100,000,000 instructions executed in
        each of the four programs. Calculate the MIPS values for each computer for each pro-
        gram.Then calculate the arithmetic and harmonic means assuming equal weights for the
        four programs, and rank the computers based on arithmetic mean and harmonic mean.
2.14.   The following table, based on data reported in the literature [HEAT84], shows the ex-
        ecution times, in seconds, for five different benchmark programs on three machines.


                                                         Processor
                               Benchmark
                                                  R         M          Z
                                   E               417       244        134
                                   F                83        70         70
                                   H                66       153        135
                                   I            39,449    35,527     66,000
                                   K               772       368        369

        a. Compute the speed metric for each processor for each benchmark, normalized to
           machine R. That is, the ratio values for R are all 1.0. Other ratios are calculated
           using Equation (2.5) with R treated as the reference system. Then compute the
           arithmetic mean value for each system using Equation (2.3). This is the approach
           taken in [HEAT84].
        b. Repeat part (a) using M as the reference machine. This calculation was not tried in
           [HEAT84].
        c. Which machine is the slowest based on each of the preceding two calculations?
        d. Repeat the calculations of parts (a) and (b) using the geometric mean, defined in
           Equation (2.6). Which machine is the slowest based on the two calculations?
```


## PDF page 85

```text
       2.15.   To clarify the results of the preceding problem, we look at a simpler example.

                                                            Processor
                                       Benchmark
                                                       X       Y      Z
                                            1          20     10     40
                                            2          40     80     20

               a. Compute the arithmetic mean value for each system using X as the reference ma-
                   chine and then using Y as the reference machine. Argue that intuitively the three
                   machines have roughly equivalent performance and that the arithmetic mean
                   gives misleading results.
               b. Compute the geometric mean value for each system using X as the reference ma-
                   chine and then using Y as the reference machine. Argue that the results are more
                   realistic than with the arithmetic mean.
       2.16.   Consider the example in Section 2.5 for the calculation of average CPI and MIPS
               rate, which yielded the result of CPI = 2.24 and MIPS rate = 178. Now assume that the
               program can be executed in eight parallel tasks or threads with roughly equal number
               of instructions executed in each task. Execution is on an 8-core system with each core
               (processor) having the same performance as the single processor originally used.
               Coordination and synchronization between the parts adds an extra 25,000 instruction
               executions to each task. Assume the same instruction mix as in the example for
               each task, but increase the CPI for memory reference with cache miss to 12 cycles
               due to contention for memory.
               a. Determine the average CPI.
               b. Determine the corresponding MIPS rate.
               c. Calculate the speedup factor.
               d. Compare the actual speedup factor with the theoretical speedup factor deter-
                   mined by Amdhal’s law.
       2.17.   A processor accesses main memory with an average access time of T2. A smaller
               cache memory is interposed between the processor and main memory. The cache has
               a significantly faster access time of T1 6 T2. The cache holds, at any time, copies of
               some main memory words and is designed so that the words more likely to be ac-
               cessed in the near future are in the cache. Assume that the probability that the next
               word accessed by the processor is in the cache is H, known as the hit ratio.
               a. For any single memory access, what is the theoretical speedup of accessing the
                   word in the cache rather than in main memory?
               b. Let T be the average access time. Express T as a function of T1, T2, and H. What is
                   the overall speedup as a function of H?
               c. In practice, a system may be designed so that the processor must first access the
                   cache to determine if the word is in the cache and, if it is not, then access main
                   memory, so that on a miss (opposite of a hit), memory access time is T1 + T2. Ex-
                   press T as a function of T1, T2, and H. Now calculate the speedup and compare to
                   the result produced in part (b).
```
