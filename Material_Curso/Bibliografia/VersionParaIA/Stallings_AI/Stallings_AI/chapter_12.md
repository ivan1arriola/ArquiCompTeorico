# Processor Structure and Function

Source: William Stallings, Computer Organization and Architecture, 8th edition (2010).


## PDF page 455

```text
                                          CHAPTER

PROCESSOR STRUCTURE
AND FUNCTION
      12.1 Processor Organization
      12.2 Register Organization
                 User-Visible Registers
                 Control and Status Registers
                 Example Microprocessor Register Organizations
      12.3 Instruction Cycle
                 The Indirect Cycle
                 Data Flow
      12.4 Instruction Pipelining
                 Pipelining Strategy
                 Pipeline Performance
                 Pipeline Hazards
                 Dealing with Branches
                 Intel 80486 Pipelining
      12.5 The x86 Processor Family
                 Register Organization
                 Interrupt Processing
      12.6 The ARM Processor
                 Processor Organization
                 Processor Modes
                 Register Organization
                 Interrupt Processing
      12.7 Recommended Reading
      12.8 Key Terms, Review Questions, and Problems

432
```


## PDF page 456

```text
                                   KEY POINTS
    ◆ A processor includes both user-visible registers and control/status regis-
      ters. The former may be referenced, implicitly or explicitly, in machine in-
      structions. User-visible registers may be general purpose or have a
      special use, such as fixed-point or floating-point numbers, addresses, in-
      dexes, and segment pointers. Control and status registers are used to con-
      trol the operation of the processor. One obvious example is the program
      counter. Another important example is a program status word (PSW)
      that contains a variety of status and condition bits. These include bits to
      reflect the result of the most recent arithmetic operation, interrupt en-
      able bits, and an indicator of whether the processor is executing in super-
      visor or user mode.
    ◆ Processors make use of instruction pipelining to speed up execution. In
      essence, pipelining involves breaking up the instruction cycle into a num-
      ber of separate stages that occur in sequence, such as fetch instruction, de-
      code instruction, determine operand addresses, fetch operands, execute
      instruction, and write operand result. Instructions move through these
      stages, as on an assembly line, so that in principle, each stage can be work-
      ing on a different instruction at the same time. The occurrence of branch-
      es and dependencies between instructions complicates the design and use
      of pipelines.



   This chapter discusses aspects of the processor not yet covered in Part Three and
   sets the stage for the discussion of RISC and superscalar architecture in Chapters 13
   and 14.
         We begin with a summary of processor organization. Registers, which form the
   internal memory of the processor, are then analyzed. We are then in a position to re-
   turn to the discussion (begun in Section 3.2) of the instruction cycle. A description of
   the instruction cycle and a common technique known as instruction pipelining com-
   plete our description. The chapter concludes with an examination of some aspects of
   the x86 and ARM organizations.



12.1 PROCESSOR ORGANIZATION

   To understand the organization of the processor, let us consider the requirements
   placed on the processor, the things that it must do:
      • Fetch instruction: The processor reads an instruction from memory (register,
        cache, main memory).
      • Interpret instruction: The instruction is decoded to determine what action is
        required.
```


## PDF page 457

```text
          • Fetch data: The execution of an instruction may require reading data from
            memory or an I/O module.
          • Process data: The execution of an instruction may require performing some
            arithmetic or logical operation on data.
          • Write data: The results of an execution may require writing data to memory or
            an I/O module.
             To do these things, it should be clear that the processor needs to store some
       data temporarily. It must remember the location of the last instruction so that it can
       know where to get the next instruction. It needs to store instructions and data tem-
       porarily while an instruction is being executed. In other words, the processor needs
       a small internal memory.
             Figure 12.1 is a simplified view of a processor, indicating its connection to the
       rest of the system via the system bus. A similar interface would be needed for any of
       the interconnection structures described in Chapter 3. The reader will recall that the
       major components of the processor are an arithmetic and logic unit (ALU) and a
       control unit (CU). The ALU does the actual computation or processing of data. The
       control unit controls the movement of data and instructions into and out of the
       processor and controls the operation of the ALU. In addition, the figure shows a
       minimal internal memory, consisting of a set of storage locations, called registers.
             Figure 12.2 is a slightly more detailed view of the processor. The data transfer
       and logic control paths are indicated, including an element labeled internal proces-
       sor bus. This element is needed to transfer data between the various registers and
       the ALU because the ALU in fact operates only on data in the internal processor
       memory. The figure also shows typical basic elements of the ALU. Note the similar-
       ity between the internal structure of the computer as a whole and the internal struc-
       ture of the processor. In both cases, there is a small collection of major elements
       (computer: processor, I/O, memory; processor: control unit,ALU, registers) connected
       by data paths.




                                         Registers


                               ALU

                                          Control
                                           unit



                                                      Control Data Address
                                                       bus    bus    bus

                                                             System
                                                              bus
                          Figure 12.1   The CPU with the System Bus
```


## PDF page 458

```text
                   Arithmetic and logic unit


                         Status flags
                                                                            •        Registers
                                                                            •
                            Shifter                                         •




                                                         Internal CPU bus
                        Complementer



                          Arithmetic
                              and
                           Boolean
                             logic

                                                                                     Control
                                                                                      unit


                                                                                Control
                                                                                 paths
             Figure 12.2 Internal Structure of the CPU



12.2 REGISTER ORGANIZATION

   As we discussed in Chapter 4, a computer system employs a memory hierarchy. At
   higher levels of the hierarchy, memory is faster, smaller, and more expensive (per
   bit). Within the processor, there is a set of registers that function as a level of mem-
   ory above main memory and cache in the hierarchy. The registers in the processor
   perform two roles:
      • User-visible registers: Enable the machine- or assembly language programmer
        to minimize main memory references by optimizing use of registers.
      • Control and status registers: Used by the control unit to control the operation
        of the processor and by privileged, operating system programs to control the
        execution of programs.
         There is not a clean separation of registers into these two categories. For exam-
   ple, on some machines the program counter is user visible (e.g., x86), but on many it
   is not. For purposes of the following discussion, however, we will use these categories.

   User-Visible Registers
   A user-visible register is one that may be referenced by means of the machine language
   that the processor executes. We can characterize these in the following categories:
      • General purpose
      • Data
```


## PDF page 459

```text
          • Address
          • Condition codes
              General-purpose registers can be assigned to a variety of functions by the pro-
       grammer. Sometimes their use within the instruction set is orthogonal to the opera-
       tion. That is, any general-purpose register can contain the operand for any opcode.
       This provides true general-purpose register use. Often, however, there are restrictions.
       For example, there may be dedicated registers for floating-point and stack operations.
              In some cases, general-purpose registers can be used for addressing functions
       (e.g., register indirect, displacement). In other cases, there is a partial or clean sepa-
       ration between data registers and address registers. Data registers may be used only
       to hold data and cannot be employed in the calculation of an operand address.
       Address registers may themselves be somewhat general purpose, or they may be de-
       voted to a particular addressing mode. Examples include the following:
          • Segment pointers: In a machine with segmented addressing (see Section 8.3), a
            segment register holds the address of the base of the segment. There may be
            multiple registers: for example, one for the operating system and one for the
            current process.
          • Index registers: These are used for indexed addressing and may be autoin-
            dexed.
          • Stack pointer: If there is user-visible stack addressing, then typically there is a
            dedicated register that points to the top of the stack. This allows implicit ad-
            dressing; that is, push, pop, and other stack instructions need not contain an ex-
            plicit stack operand.
              There are several design issues to be addressed here. An important issue is
       whether to use completely general-purpose registers or to specialize their use. We
       have already touched on this issue in the preceding chapter because it affects in-
       struction set design. With the use of specialized registers, it can generally be implicit
       in the opcode which type of register a certain operand specifier refers to. The
       operand specifier must only identify one of a set of specialized registers rather than
       one out of all the registers, thus saving bits. On the other hand, this specialization
       limits the programmer’s flexibility.
              Another design issue is the number of registers, either general purpose or data
       plus address, to be provided.Again, this affects instruction set design because more reg-
       isters require more operand specifier bits. As we previously discussed, somewhere be-
       tween 8 and 32 registers appears optimum [LUND77]. Fewer registers result in more
       memory references; more registers do not noticeably reduce memory references (e.g.,
       see [WILL90]). However, a new approach, which finds advantage in the use of hun-
       dreds of registers, is exhibited in some RISC systems and is discussed in Chapter 13.
              Finally, there is the issue of register length. Registers that must hold addresses
       obviously must be at least long enough to hold the largest address. Data registers
       should be able to hold values of most data types. Some machines allow two contigu-
       ous registers to be used as one for holding double-length values.
              A final category of registers, which is at least partially visible to the user, holds
       condition codes (also referred to as flags). Condition codes are bits set by the
       processor hardware as the result of operations. For example, an arithmetic operation
```


## PDF page 460

```text
Table 12.1 Condition Codes

                  Advantages                                           Disadvantages

  1. Because condition codes are set by normal       1. Condition codes add complexity, both to the
     arithmetic and data movement instructions,         hardware and software. Condition code bits
     they should reduce the number of COM-              are often modified in different ways by
     PARE and TEST instructions needed.                 different instructions, making life more
  2. Conditional instructions, such as BRANCH           difficult for both the microprogrammer and
     are simplified relative to composite instruc-      compiler writer.
     tions, such as TEST AND BRANCH.                 2. Condition codes are irregular; they are typi-
                                                        cally not part of the main data path, so they
  3. Condition codes facilitate multiway branch-        require extra hardware connections.
     es. For example, a TEST instruction can be      3. Often condition code machines must add spe-
     followed by two branches, one on less than         cial non-condition-code instructions for special
     or equal to zero and one on greater than           situations anyway, such as bit checking, loop
     zero.                                              control, and atomic semaphore operations.
                                                     4. In a pipelined implementation, condition
                                                        codes require special synchronization to
                                                        avoid conflicts.



may produce a positive, negative, zero, or overflow result. In addition to the result it-
self being stored in a register or memory, a condition code is also set. The code may
subsequently be tested as part of a conditional branch operation.
       Condition code bits are collected into one or more registers. Usually, they
form part of a control register. Generally, machine instructions allow these bits to be
read by implicit reference, but the programmer cannot alter them.
       Many processors, including those based on the IA-64 architecture and the
MIPS processors, do not use condition codes at all. Rather, conditional branch in-
structions specify a comparison to be made and act on the result of the comparison,
without storing a condition code. Table 12.1, based on [DERO87], lists key advan-
tages and disadvantages of condition codes.
       In some machines, a subroutine call will result in the automatic saving of all
user-visible registers, to be restored on return. The processor performs the saving
and restoring as part of the execution of call and return instructions. This allows
each subroutine to use the user-visible registers independently. On other machines,
it is the responsibility of the programmer to save the contents of the relevant user-
visible registers prior to a subroutine call, by including instructions for this purpose
in the program.

Control and Status Registers
There are a variety of processor registers that are employed to control the operation
of the processor. Most of these, on most machines, are not visible to the user. Some
of them may be visible to machine instructions executed in a control or operating
system mode.
      Of course, different machines will have different register organizations and
use different terminology. We list here a reasonably complete list of register types,
with a brief description.
```


## PDF page 461

```text
            Four registers are essential to instruction execution:
          • Program counter (PC): Contains the address of an instruction to be fetched
          • Instruction register (IR): Contains the instruction most recently fetched
          • Memory address register (MAR): Contains the address of a location in memory
          • Memory buffer register (MBR): Contains a word of data to be written to
            memory or the word most recently read
             Not all processors have internal registers designated as MAR and MBR, but
       some equivalent buffering mechanism is needed whereby the bits to be trans-
       ferred to the system bus are staged and the bits to be read from the data bus are
       temporarily stored.
             Typically, the processor updates the PC after each instruction fetch so that the
       PC always points to the next instruction to be executed. A branch or skip instruction
       will also modify the contents of the PC. The fetched instruction is loaded into an IR,
       where the opcode and operand specifiers are analyzed. Data are exchanged with
       memory using the MAR and MBR. In a bus-organized system, the MAR connects
       directly to the address bus, and the MBR connects directly to the data bus. User-
       visible registers, in turn, exchange data with the MBR.
             The four registers just mentioned are used for the movement of data between
       the processor and memory. Within the processor, data must be presented to the
       ALU for processing. The ALU may have direct access to the MBR and user-visible
       registers. Alternatively, there may be additional buffering registers at the boundary
       to the ALU; these registers serve as input and output registers for the ALU and ex-
       change data with the MBR and user-visible registers.
             Many processor designs include a register or set of registers, often known as
       the program status word (PSW), that contain status information. The PSW typically
       contains condition codes plus other status information. Common fields or flags in-
       clude the following:
          • Sign: Contains the sign bit of the result of the last arithmetic operation.
          • Zero: Set when the result is 0.
          • Carry: Set if an operation resulted in a carry (addition) into or borrow (sub-
            traction) out of a high-order bit. Used for multiword arithmetic operations.
          • Equal: Set if a logical compare result is equality.
          • Overflow: Used to indicate arithmetic overflow.
          • Interrupt Enable/Disable: Used to enable or disable interrupts.
          • Supervisor: Indicates whether the processor is executing in supervisor or
            user mode. Certain privileged instructions can be executed only in supervi-
            sor mode, and certain areas of memory can be accessed only in supervisor
            mode.
             A number of other registers related to status and control might be found in a
       particular processor design. There may be a pointer to a block of memory contain-
       ing additional status information (e.g., process control blocks). In machines using
       vectored interrupts, an interrupt vector register may be provided. If a stack is used
       to implement certain functions (e.g., subroutine call), then a system stack pointer is
```


## PDF page 462

```text
      needed. A page table pointer is used with a virtual memory system. Finally, registers
      may be used in the control of I/O operations.
            A number of factors go into the design of the control and status register orga-
      nization. One key issue is operating system support. Certain types of control infor-
      mation are of specific utility to the operating system. If the processor designer has a
      functional understanding of the operating system to be used, then the register orga-
      nization can to some extent be tailored to the operating system.
            Another key design decision is the allocation of control information between
      registers and memory. It is common to dedicate the first (lowest) few hundred or
      thousand words of memory for control purposes. The designer must decide how
      much control information should be in registers and how much in memory. The
      usual trade-off of cost versus speed arises.

      Example Microprocessor Register Organizations
      It is instructive to examine and compare the register organization of comparable
      systems. In this section, we look at two 16-bit microprocessors that were designed at
      about the same time: the Motorola MC68000 [STRI79] and the Intel 8086
      [MORS78]. Figures 12.3a and b depict the register organization of each; purely in-
      ternal registers, such as a memory address register, are not shown.
             The MC68000 partitions its 32-bit registers into eight data registers and nine ad-
      dress registers. The eight data registers are used primarily for data manipulation and
      are also used in addressing as index registers. The width of the registers allows 8-, 16-,

            Data registers               General registers              General registers
D0                                     AX Accumulator         EAX                      AX
D1                                     BX    Base             EBX                      BX
D2                                     CX    Count            ECX                      CX
D3                                     DX    Data             EDX                      DX
D4
D5                                      Pointers and index    ESP                      SP
D6                                     SP    Stack ptr        EBP                      BP
D7                                     BP    Base ptr         ESI                      SI
                                       SI Source index        EDI                      DI
          Address registers            DI Dest index
A0                                                                      Program status
A1                                           Segment                     FLAGS register
A2                                     CS      Code                    Instruction pointer
A3                                     DS      Data
                                                                       (c) 80386—Pentium 4
A4                                     SS     Stack
A5                                     ES     Extrat
A6
A7´                                       Program status
                                               Flags
                                             Instr ptr
           Program status
                                             (b) 8086
           Program counter
                     Status register

            (a) MC68000
Figure 12.3 Example Microprocessor Register Organizations
```


## PDF page 463

```text
       and 32-bit data operations, determined by opcode.The address registers contain 32-bit
       (no segmentation) addresses; two of these registers are also used as stack pointers, one
       for users and one for the operating system, depending on the current execution mode.
       Both registers are numbered 7, because only one can be used at a time. The MC68000
       also includes a 32-bit program counter and a 16-bit status register.
              The Motorola team wanted a very regular instruction set, with no special-
       purpose registers. A concern for code efficiency led them to divide the registers into
       two functional components, saving one bit on each register specifier. This seems a
       reasonable compromise between complete generality and code compaction.
              The Intel 8086 takes a different approach to register organization. Every regis-
       ter is special purpose, although some registers are also usable as general purpose.
       The 8086 contains four 16-bit data registers that are addressable on a byte or 16-bit
       basis, and four 16-bit pointer and index registers. The data registers can be used as
       general purpose in some instructions. In others, the registers are used implicitly. For
       example, a multiply instruction always uses the accumulator. The four pointer regis-
       ters are also used implicitly in a number of operations; each contains a segment off-
       set. There are also four 16-bit segment registers. Three of the four segment registers
       are used in a dedicated, implicit fashion, to point to the segment of the current in-
       struction (useful for branch instructions), a segment containing data, and a segment
       containing a stack, respectively. These dedicated and implicit uses provide for com-
       pact encoding at the cost of reduced flexibility. The 8086 also includes an instruction
       pointer and a set of 1-bit status and control flags.
              The point of this comparison should be clear. There is no universally accepted
       philosophy concerning the best way to organize processor registers [TOON81]. As
       with overall instruction set design and so many other processor design issues, it is
       still a matter of judgment and taste.
              A second instructive point concerning register organization design is illustrated
       in Figure 12.3c. This figure shows the user-visible register organization for the Intel
       80386 [ELAY85], which is a 32-bit microprocessor designed as an extension of the
       8086.1 The 80386 uses 32-bit registers. However, to provide upward compatibility for
       programs written on the earlier machine, the 80386 retains the original register organi-
       zation embedded in the new organization. Given this design constraint, the architects
       of the 32-bit processors had limited flexibility in designing the register organization.


 12.3 INSTRUCTION CYCLE

       In Section 3.2, we described the processor’s instruction cycle (Figure 3.9). To recall,
       an instruction cycle includes the following stages:
           • Fetch: Read the next instruction from memory into the processor.
           • Execute: Interpret the opcode and perform the indicated operation.
           • Interrupt: If interrupts are enabled and an interrupt has occurred, save the
             current process state and service the interrupt.

       1
        Because the MC68000 already uses 32-bit registers, the MC68020 [MACD84], which is a full 32-bit
       architecture, uses the same register organization.
```


## PDF page 464

```text
                                         Fetch




                   Interrupt                                Indirect




                                        Execute


                  Figure 12.4 The Instruction Cycle



    We are now in a position to elaborate somewhat on the instruction cycle. First,
we must introduce one additional stage, known as the indirect cycle.

The Indirect Cycle
We have seen, in Chapter 11, that the execution of an instruction may involve one or
more operands in memory, each of which requires a memory access. Further, if indi-
rect addressing is used, then additional memory accesses are required.
      We can think of the fetching of indirect addresses as one more instruction
stages. The result is shown in Figure 12.4. The main line of activity consists of alter-
nating instruction fetch and instruction execution activities. After an instruction is
fetched, it is examined to determine if any indirect addressing is involved. If so, the
required operands are fetched using indirect addressing. Following execution, an in-
terrupt may be processed before the next instruction fetch.
      Another way to view this process is shown in Figure 12.5, which is a revised
version of Figure 3.12. This illustrates more correctly the nature of the instruction
cycle. Once an instruction is fetched, its operand specifiers must be identified. Each
input operand in memory is then fetched, and this process may require indirect ad-
dressing. Register-based operands need not be fetched. Once the opcode is executed,
a similar process may be needed to store the result in main memory.

Data Flow
The exact sequence of events during an instruction cycle depends on the design
of the processor. We can, however, indicate in general terms what must happen.
Let us assume that a processor that employs a memory address register (MAR),
a memory buffer register (MBR), a program counter (PC), and an instruction
register (IR).
      During the fetch cycle, an instruction is read from memory. Figure 12.6 shows
the flow of data during this cycle. The PC contains the address of the next instruc-
tion to be fetched. This address is moved to the MAR and placed on the address bus.
```


## PDF page 465

```text
442




                                                   Indirection                            Indirection



       Instruction                                  Operand                               Operand
          fetch                                      fetch                                 store




                                                           Multiple                                Multiple
                                                           operands                                results


       Instruction        Instruction               Operand                                Operand
                                                                          Data                                Interrupt
         address           operation                 address                                address                       Interrupt
                                                                        operation                               check
       calculation         decoding                calculation                            calculation



                         Instruction complete,                        Return for string       No
                         fetcth next instruction                      or vector data          interrupt

      Figure 12.5    Instruction Cycle State Diagram
```


## PDF page 466

```text
                         CPU


                   PC           MAR
                                                                      Memory

                               Control
                                unit



                   IR           MBR


                                           Address Data Control
                                             bus   bus   bus
               MBR  Memory buffer register
               MAR  Memory address register
               IR  Instruction register
               PC  Program counter
               Figure 12.6 Data Flow, Fetch Cycle


The control unit requests a memory read, and the result is placed on the data bus
and copied into the MBR and then moved to the IR. Meanwhile, the PC is incre-
mented by 1, preparatory for the next fetch.
      Once the fetch cycle is over, the control unit examines the contents of the IR
to determine if it contains an operand specifier using indirect addressing. If so, an
indirect cycle is performed. As shown in Figure 12.7, this is a simple cycle. The right-
most N bits of the MBR, which contain the address reference, are transferred to the
MAR. Then the control unit requests a memory read, to get the desired address of
the operand into the MBR.
      The fetch and indirect cycles are simple and predictable. The execute cycle
takes many forms; the form depends on which of the various machine instructions is
in the IR. This cycle may involve transferring data among registers, read or write
from memory or I/O, and/or the invocation of the ALU.


                         CPU


                                 MAR
                                                                      Memory

                               Control
                                unit



                                 MBR


                                               Address Data Control
                                                 bus   bus   bus
               Figure 12.7   Data Flow, Indirect Cycle
```


## PDF page 467

```text
                                CPU


                          PC          MAR
                                                                        Memory

                                      Control
                                       Unit



                                       MBR


                                                 Address Data Control
                                                   bus   bus   bus
                       Figure 12.8 Data Flow, Interrupt Cycle



             Like the fetch and indirect cycles, the interrupt cycle is simple and predictable
       (Figure 12.8). The current contents of the PC must be saved so that the processor
       can resume normal activity after the interrupt. Thus, the contents of the PC are
       transferred to the MBR to be written into memory. The special memory location
       reserved for this purpose is loaded into the MAR from the control unit. It might,
       for example, be a stack pointer. The PC is loaded with the address of the interrupt
       routine. As a result, the next instruction cycle will begin by fetching the appropriate
       instruction.


 12.4 INSTRUCTION PIPELINING

       As computer systems evolve, greater performance can be achieved by taking advan-
       tage of improvements in technology, such as faster circuitry. In addition, organiza-
       tional enhancements to the processor can improve performance. We have already
       seen some examples of this, such as the use of multiple registers rather than a single
       accumulator, and the use of a cache memory. Another organizational approach,
       which is quite common, is instruction pipelining.

       Pipelining Strategy
       Instruction pipelining is similar to the use of an assembly line in a manufacturing
       plant. An assembly line takes advantage of the fact that a product goes through var-
       ious stages of production. By laying the production process out in an assembly line,
       products at various stages can be worked on simultaneously. This process is also re-
       ferred to as pipelining, because, as in a pipeline, new inputs are accepted at one end
       before previously accepted inputs appear as outputs at the other end.
             To apply this concept to instruction execution, we must recognize that, in fact,
       an instruction has a number of stages. Figures 12.5, for example, breaks the instruc-
       tion cycle up into 10 tasks, which occur in sequence. Clearly, there should be some
       opportunity for pipelining.
```


## PDF page 468

```text
             Instruction                 Instruction                    Result
                             Fetch                          Execute


                                      (a) Simplified view


                            Wait        New address              Wait



             Instruction                 Instruction                    Result
                             Fetch                          Execute



                            Discard
                                      (b) Expanded view
           Figure 12.9 Two-Stage Instruction Pipeline


       As a simple approach, consider subdividing instruction processing into two
stages: fetch instruction and execute instruction. There are times during the execu-
tion of an instruction when main memory is not being accessed. This time could be
used to fetch the next instruction in parallel with the execution of the current one.
Figure 12.9a depicts this approach. The pipeline has two independent stages. The
first stage fetches an instruction and buffers it. When the second stage is free, the first
stage passes it the buffered instruction. While the second stage is executing the in-
struction, the first stage takes advantage of any unused memory cycles to fetch and
buffer the next instruction. This is called instruction prefetch or fetch overlap. Note
that this approach, which involves instruction buffering, requires more registers. In
general, pipelining requires registers to store data between stages.
       It should be clear that this process will speed up instruction execution. If the
fetch and execute stages were of equal duration, the instruction cycle time would be
halved. However, if we look more closely at this pipeline (Figure 12.9b), we will see
that this doubling of execution rate is unlikely for two reasons:
  1. The execution time will generally be longer than the fetch time. Execution will
     involve reading and storing operands and the performance of some operation.
     Thus, the fetch stage may have to wait for some time before it can empty its
     buffer.
  2. A conditional branch instruction makes the address of the next instruction to
     be fetched unknown. Thus, the fetch stage must wait until it receives the next
     instruction address from the execute stage. The execute stage may then have
     to wait while the next instruction is fetched.
Guessing can reduce the time loss from the second reason. A simple rule is the fol-
lowing: When a conditional branch instruction is passed on from the fetch to the ex-
ecute stage, the fetch stage fetches the next instruction in memory after the branch
instruction. Then, if the branch is not taken, no time is lost. If the branch is taken, the
fetched instruction must be discarded and a new instruction fetched.
```


## PDF page 469

```text
            While these factors reduce the potential effectiveness of the two-stage pipeline,
       some speedup occurs. To gain further speedup, the pipeline must have more stages.
       Let us consider the following decomposition of the instruction processing.
          • Fetch instruction (FI): Read the next expected instruction into a buffer.
          • Decode instruction (DI): Determine the opcode and the operand specifiers.
          • Calculate operands (CO): Calculate the effective address of each source
            operand. This may involve displacement, register indirect, indirect, or other
            forms of address calculation.
          • Fetch operands (FO): Fetch each operand from memory. Operands in regis-
            ters need not be fetched.
          • Execute instruction (EI): Perform the indicated operation and store the result,
            if any, in the specified destination operand location.
          • Write operand (WO): Store the result in memory.
             With this decomposition, the various stages will be of more nearly equal dura-
       tion. For the sake of illustration, let us assume equal duration. Using this assump-
       tion, Figure 12.10 shows that a six-stage pipeline can reduce the execution time for 9
       instructions from 54 time units to 14 time units.
             Several comments are in order: The diagram assumes that each instruction
       goes through all six stages of the pipeline. This will not always be the case. For ex-
       ample, a load instruction does not need the WO stage. However, to simplify the
       pipeline hardware, the timing is set up assuming that each instruction requires all six
       stages. Also, the diagram assumes that all of the stages can be performed in parallel.
       In particular, it is assumed that there are no memory conflicts. For example, the FI,


                                    Time


                          1    2    3      4    5    6    7    8    9    10   11   12   13   14

          Instruction 1   FI   DI   CO     FO   EI   WO

          Instruction 2        FI   DI     CO   FO   EI   WO

          Instruction 3             FI     DI   CO   FO   EI   WO

          Instruction 4                    FI   DI   CO   FO   EI   WO

          Instruction 5                         FI   DI   CO   FO   EI   WO

          Instruction 6                              FI   DI   CO   FO   EI   WO

          Instruction 7                                   FI   DI   CO   FO   EI   WO

          Instruction 8                                        FI   DI   CO   FO   EI   WO

          Instruction 9                                             FI   DI   CO   FO   EI   WO

          Figure 12.10 Timing Diagram for Instruction Pipeline Operation
```


## PDF page 470

```text
FO, and WO stages involve a memory access. The diagram implies that all these ac-
cesses can occur simultaneously. Most memory systems will not permit that. Howev-
er, the desired value may be in cache, or the FO or WO stage may be null. Thus,
much of the time, memory conflicts will not slow down the pipeline.
       Several other factors serve to limit the performance enhancement. If the six
stages are not of equal duration, there will be some waiting involved at various
pipeline stages, as discussed before for the two-stage pipeline. Another difficulty is
the conditional branch instruction, which can invalidate several instruction fetches.
A similar unpredictable event is an interrupt. Figure 12.11 illustrates the effects of
the conditional branch, using the same program as Figure 12.10. Assume that in-
struction 3 is a conditional branch to instruction 15. Until the instruction is execut-
ed, there is no way of knowing which instruction will come next. The pipeline, in this
example, simply loads the next instruction in sequence (instruction 4) and proceeds.
In Figure 12.10, the branch is not taken, and we get the full performance benefit of
the enhancement. In Figure 12.11, the branch is taken. This is not determined until
the end of time unit 7. At this point, the pipeline must be cleared of instructions that
are not useful. During time unit 8, instruction 15 enters the pipeline. No instructions
complete during time units 9 through 12; this is the performance penalty incurred
because we could not anticipate the branch. Figure 12.12 indicates the logic needed
for pipelining to account for branches and interrupts.
       Other problems arise that did not appear in our simple two-stage organization.
The CO stage may depend on the contents of a register that could be altered by a
previous instruction that is still in the pipeline. Other such register and memory con-
flicts could occur. The system must contain logic to account for this type of conflict.
       To clarify pipeline operation, it might be useful to look at an alternative depic-
tion. Figures 12.10 and 12.11 show the progression of time horizontally across the

                             Time                                  Branch penalty

                   1    2    3      4    5    6     7    8    9       10   11       12   13   14

   Instruction 1   FI   DI   CO     FO   EI   WO

   Instruction 2        FI   DI     CO   FO   EI   WO

   Instruction 3             FI     DI   CO   FO    EI   WO

   Instruction 4                    FI   DI   CO   FO

   Instruction 5                         FI   DI   CO

   Instruction 6                              FI    DI

   Instruction 7                                    FI

  Instruction 15                                         FI   DI     CO    FO       EI   WO

  Instruction 16                                              FI      DI   CO   FO       EI   WO

  Figure 12.11 The Effect of a Conditional Branch on Instruction Pipeline Operation
```


## PDF page 471

```text
                                                               Fetch
                                                            instruction
                                                       FI

                                                              Decode
                                                      DI    instruction



                                                             Calculate
                                                     CO      operands




                                                     Yes     Uncon-
                                                             ditional
                                                             branch?


                                                             No

                                                               Fetch
                                                      FO     operands



                                                              Execute
                                                      EI    instruction



                                Update                        Write
                                 PC                  WO      operands



                                Empty
                                 pipe                         Branch
                                                      Yes                 No
                                                                or
                                                            interrupt?



                 Figure 12.12    Six-Stage CPU Instruction Pipeline



       figures, with each row showing the progress of an individual instruction. Figure 12.13
       shows same sequence of events, with time progressing vertically down the figure,
       and each row showing the state of the pipeline at a given point in time. In Figure
       12.13a (which corresponds to Figure 12.10), the pipeline is full at time 6, with 6 dif-
       ferent instructions in various stages of execution, and remains full through time 9;
       we assume that instruction I9 is the last instruction to be executed. In Figure 12.13b,
       (which corresponds to Figure 12.11), the pipeline is full at times 6 and 7. At time 7,
       instruction 3 is in the execute stage and executes a branch to instruction 15. At this
       point, instructions I4 through I7 are flushed from the pipeline, so that at time 8, only
       two instructions are in the pipeline, I3 and I15.
```


## PDF page 472

```text
                    FI DI CO FO EI WO                         FI DI CO FO EI WO

               1    I1                                  1     I1

               2    I2   I1                             2     I2    I1

               3    I3   I2   I1                        3     I3    I2   I1

               4    I4   I3   I2   I1                   4     I4    I3   I2   I1

               5    I5   I4   I3   I2   I1              5     I5    I4   I3   I2   I1

               6    I6   I5   I4   I3   I2   I1         6     I6    I5   I4   I3   I2   I1
        Time




               7    I7   I6   I5   I4   I3   I2         7     I7    I6   I5   I4   I3   I2

               8    I8   I7   I6   I5   I4   I3         8     I15                       I3

               9    I9   I8   I7   I6   I5   I4         9     I16 I15

               10        I9   I8   I7   I6   I5         10          I16 I15

               11             I9   I8   I7   I6         11               I16 I15

               12                  I9   I8   I7         12                    I16 I15

               13                       I9   I8         13                         I16 I15

               14                            I9         14                              I16

                         (a) No branches                      (b) With conditional branch
       Figure 12.13       An Alternative Pipeline Depiction




     From the preceding discussion, it might appear that the greater the number of
stages in the pipeline, the faster the execution rate. Some of the IBM S/360 design-
ers pointed out two factors that frustrate this seemingly simple pattern for high-
performance design [ANDE67a], and they remain elements that designer must still
consider:
  1. At each stage of the pipeline, there is some overhead involved in moving data
     from buffer to buffer and in performing various preparation and delivery
     functions. This overhead can appreciably lengthen the total execution time of
     a single instruction. This is significant when sequential instructions are logical-
     ly dependent, either through heavy use of branching or through memory ac-
     cess dependencies.
  2. The amount of control logic required to handle memory and register depen-
     dencies and to optimize the use of the pipeline increases enormously with the
     number of stages. This can lead to a situation where the logic controlling the
     gating between stages is more complex than the stages being controlled.
     Another consideration is latching delay: It takes time for pipeline buffers to
operate and this adds to instruction cycle time.
     Instruction pipelining is a powerful technique for enhancing performance but
requires careful design to achieve optimum results with reasonable complexity.
```


## PDF page 473

```text
       Pipeline Performance
       In this subsection, we develop some simple measures of pipeline performance and
       relative speedup (based on a discussion in [HWAN93]). The cycle time t of an in-
       struction pipeline is the time needed to advance a set of instructions one stage
       through the pipeline; each column in Figures 12.10 and 12.11 represents one cycle
       time. The cycle time can be determined as
                               t = max [ti] + d = tm + d             1 … i … k
                                       i
       where
             ti = time delay of the circuitry in the ith stage of the pipeline
             tm = maximum stage delay (delay through stage which experiences the
                  largest delay)
             k = number of stages in the instruction pipeline
             d = time delay of a latch, needed to advance signals and data from one stage
                  to the next
             In general, the time delay d is equivalent to a clock pulse and tm W d. Now
       suppose that n instructions are processed, with no branches. Let Tk,n be the total
       time required for a pipeline with k stages to execute n instructions. Then
                                            Tk,n = [k + (n - 1)]t                                  (12.1)
             A total of k cycles are required to complete the execution of the first instruc-
       tion, and the remaining n - 1 instructions require n - 1 cycles.2 This equation is
       easily verified from Figures 12.10. The ninth instruction completes at time cycle 14:
                                                14 = [6 + (9 - 1)]
             Now consider a processor with equivalent functions but no pipeline, and as-
       sume that the instruction cycle time is kt. The speedup factor for the instruction
       pipeline compared to execution without the pipeline is defined as
                                     T1,n            nkt             nk
                              Sk =          =                  =                                   (12.2)
                                     Tk,n       [k + (n - 1)]t   k + (n - 1)
             Figure 12.14a plots the speedup factor as a function of the number of instruc-
       tions that are executed without a branch. As might be expected, at the limit (n S q),
       we have a k-fold speedup. Figure 12.14b shows the speedup factor as a function of
       the number of stages in the instruction pipeline.3 In this case, the speedup factor ap-
       proaches the number of instructions that can be fed into the pipeline without
       branches. Thus, the larger the number of pipeline stages, the greater the potential for
       speedup. However, as a practical matter, the potential gains of additional pipeline
       stages are countered by increases in cost, delays between stages, and the fact that
       branches will be encountered requiring the flushing of the pipeline.

       2
         We are being a bit sloppy here. The cycle time will only equal the maximum value of t when all the
       stages are full. At the beginning, the cycle time may be less for the first one or few cycles.
       3
         Note that the x-axis is logarithmic in Figure 12.14a and linear in Figure 12.14b.
```


## PDF page 474

```text
                         12

                         10                                          k  12 stages




        Speedup factor
                          8
                                                                                      k  9 stages
                          6
                                                                                     k  6 stages
                          4

                          2

                          0
                              1   2       4          8          16         32            64          128
                                          Number of instructions (log scale)
                                                         (a)

                         14

                         12
                                                                n  30 instructions
                         10
        Speedup factor




                         8                                                      n  20 instructions

                         6                                                 n  10 instructions
                         4

                         2

                          0
                              0       5                   10                    15                   20
                                                  Number of stages
                                                          (b)
       Figure 12.14 Speedup Factors with Instruction Pipelining


Pipeline Hazards
In the previous subsection, we mentioned some of the situations that can result in
less than optimal pipeline performance. In this subsection, we examine this issue in
a more systematic way. Chapter 14 revisits this issue, in more detail, after we have in-
troduced the complexities found in superscalar pipeline organizations.
       A pipeline hazard occurs when the pipeline, or some portion of the pipeline,
must stall because conditions do not permit continued execution. Such a pipeline
stall is also referred to as a pipeline bubble. There are three types of hazards:
resource, data, and control.
RESOURCE HAZARDS A resource hazard occurs when two (or more) instructions
that are already in the pipeline need the same resource. The result is that the in-
structions must be executed in serial rather than parallel for a portion of the
pipeline. A resource hazard is sometime referred to as a structural hazard.
      Let us consider a simple example of a resource hazard.Assume a simplified five-
stage pipeline, in which each stage takes one clock cycle. Figure 12.15a shows the ideal
```


## PDF page 475

```text
                                                                Clock cycle
                                           1    2        3      4     5       6     7      8    9

                                      I1   FI   DI      FO     EI    WO




                        Instrutcion
                                      I2        FI      DI     FO     EI   WO

                                      I3                FI     DI    FO       EI   WO

                                      I4                       FI     DI    FO     EI      WO

                                                     (a) Five-stage pipeline, ideal case


                                                                Clock cycle
                                           1    2        3      4     5       6     7      8    9

                                      I1   FI   DI      FO     EI    WO
                        Instrutcion




                                      I2        FI      DI     FO     EI   WO

                                      I3                Idle   FI     DI    FO     EI      WO

                                      I4                              FI      DI   FO      EI   WO

                                                     (b) I1 source operand in memory
                        Figure 12.15 Example of Resource Hazard



       case, in which a new instruction enters the pipeline each clock cycle. Now assume that
       main memory has a single port and that all instruction fetches and data reads and
       writes must be performed one at a time. Further, ignore the cache. In this case, an
       operand read to or write from memory cannot be performed in parallel with an in-
       struction fetch. This is illustrated in Figure 12.15b, which assumes that the source
       operand for instruction I1 is in memory, rather than a register. Therefore, the fetch in-
       struction stage of the pipeline must idle for one cycle before beginning the instruction
       fetch for instruction I3. The figure assumes that all other operands are in registers.
              Another example of a resource conflict is a situation in which multiple in-
       structions are ready to enter the execute instruction phase and there is a single
       ALU. One solutions to such resource hazards is to increase available resources, such
       as having multiple ports into main memory and multiple ALU units.




                                                                                        Reservation Table Analyzer

             One approach to analyzing resource conflicts and aiding in the design of
       pipelines is the reservation table. We examine reservation tables in Appendix I.
```


## PDF page 476

```text
DATA HAZARDS A data hazard occurs when there is a conflict in the access of an
operand location. In general terms, we can state the hazard in this form: Two in-
structions in a program are to be executed in sequence and both access a particular
memory or register operand. If the two instructions are executed in strict sequence,
no problem occurs. However, if the instructions are executed in a pipeline, then it is
possible for the operand value to be updated in such a way as to produce a different
result than would occur with strict sequential execution. In other words, the pro-
gram produces an incorrect result because of the use of pipelining.
      As an example, consider the following x86 machine instruction sequence:

                 ADD EAX, EBX                   /* EAX = EAX + EBX
                 SUB ECX, EAX                   /* ECX = ECX - EAX

       The first instruction adds the contents of the 32-bit registers EAX and EBX
and stores the result in EAX. The second instruction subtracts the contents of EAX
from ECX and stores the result in ECX. Figure 12.16 shows the pipeline behavior.
The ADD instruction does not update register EAX until the end of stage 5, which
occurs at clock cycle 5. But the SUB instruction needs that value at the beginning of
its stage 2, which occurs at clock cycle 4. To maintain correct operation, the pipeline
must stall for two clocks cycles. Thus, in the absence of special hardware and specif-
ic avoidance algorithms, such a data hazard results in inefficient pipeline usage.
       There are three types of data hazards;
   • Read after write (RAW), or true dependency: An instruction modifies a regis-
     ter or memory location and a succeeding instruction reads the data in that
     memory or register location. A hazard occurs if the read takes place before the
     write operation is complete.
   • Write after read (RAW), or antidependency: An instruction reads a register or
     memory location and a succeeding instruction writes to the location. A hazard
     occurs if the write operation completes before the read operation takes place.
   • Write after write (RAW), or output dependency: Two instructions both write
     to the same location. A hazard occurs if the write operations take place in the
     reverse order of the intended sequence.
     The example of Figure 12.16 is a RAW hazard. The other two hazards are best
discussed in the context of superscalar organization, discussed in Chapter 14.

                                                       Clock cycle
                                  1   2    3     4          5   6    7    8    9    10

           ADD EAX, EBX          FI   DI   FO    EI     WO

           SUB ECX, EAX               FI   DI        Idle       FO   EI   WO

                          I3               FI                   DI   FO   EI   WO

                          I4                                    FI   DI   FO   EI   WO

           Figure 12.16        Example of Data Hazard
```


## PDF page 477

```text
       CONTROL HAZARDS A control hazard, also known as a branch hazard, occurs
       when the pipeline makes the wrong decision on a branch prediction and therefore
       brings instructions into the pipeline that must subsequently be discarded. We discuss
       approaches to dealing with control hazards next.

       Dealing with Branches
       One of the major problems in designing an instruction pipeline is assuring a steady
       flow of instructions to the initial stages of the pipeline. The primary impediment, as
       we have seen, is the conditional branch instruction. Until the instruction is actually
       executed, it is impossible to determine whether the branch will be taken or not.
            A variety of approaches have been taken for dealing with conditional branches:
          • Multiple streams
          • Prefetch branch target
          • Loop buffer
          • Branch prediction
          • Delayed branch

       MULTIPLE STREAMS A simple pipeline suffers a penalty for a branch instruction be-
       cause it must choose one of two instructions to fetch next and may make the wrong
       choice. A brute-force approach is to replicate the initial portions of the pipeline and
       allow the pipeline to fetch both instructions, making use of two streams. There are
       two problems with this approach:
          • With multiple pipelines there are contention delays for access to the registers
            and to memory.
          • Additional branch instructions may enter the pipeline (either stream) before
            the original branch decision is resolved. Each such instruction needs an addi-
            tional stream.
       Despite these drawbacks, this strategy can improve performance. Examples of ma-
       chines with two or more pipeline streams are the IBM 370/168 and the IBM 3033.
       PREFETCH BRANCH TARGET When a conditional branch is recognized, the target
       of the branch is prefetched, in addition to the instruction following the branch. This
       target is then saved until the branch instruction is executed. If the branch is taken,
       the target has already been prefetched.
             The IBM 360/91 uses this approach.
       LOOP BUFFER A loop buffer is a small, very-high-speed memory maintained by the
       instruction fetch stage of the pipeline and containing the n most recently fetched in-
       structions, in sequence. If a branch is to be taken, the hardware first checks whether
       the branch target is within the buffer. If so, the next instruction is fetched from the
       buffer. The loop buffer has three benefits:
         1. With the use of prefetching, the loop buffer will contain some instruction se-
            quentially ahead of the current instruction fetch address. Thus, instructions
            fetched in sequence will be available without the usual memory access time.
```


## PDF page 478

```text
                  Branch address




                                                            Instruction to be
                              8                           decoded in case of hit
                                      Loop buffer
                                      (256 bytes)




                                         Most significant address bits
                                         compared to determine a hit
                  Figure 12.17 Loop Buffer


  2. If a branch occurs to a target just a few locations ahead of the address of the
     branch instruction, the target will already be in the buffer. This is useful for the
     rather common occurrence of IF–THEN and IF–THEN–ELSE sequences.
  3. This strategy is particularly well suited to dealing with loops, or iterations;
     hence the name loop buffer. If the loop buffer is large enough to contain all
     the instructions in a loop, then those instructions need to be fetched from
     memory only once, for the first iteration. For subsequent iterations, all the
     needed instructions are already in the buffer.
      The loop buffer is similar in principle to a cache dedicated to instructions. The
differences are that the loop buffer only retains instructions in sequence and is
much smaller in size and hence lower in cost.
      Figure 12.17 gives an example of a loop buffer. If the buffer contains 256 bytes,
and byte addressing is used, then the least significant 8 bits are used to index the
buffer. The remaining most significant bits are checked to determine if the branch
target lies within the environment captured by the buffer.
      Among the machines using a loop buffer are some of the CDC machines (Star-
100, 6600, 7600) and the CRAY-1. A specialized form of loop buffer is available on
the Motorola 68010, for executing a three-instruction loop involving the DBcc
(decrement and branch on condition) instruction (see Problem 12.14). A three-word
buffer is maintained, and the processor executes these instructions repeatedly until
the loop condition is satisfied.




                                                            Branch Prediction Simulator
                                                                  Branch Target Buffer
BRANCH PREDICTION Various techniques can be used to predict whether a branch
will be taken. Among the more common are the following:
   • Predict never taken
   • Predict always taken
```


## PDF page 479

```text
          • Predict by opcode
          • Taken/not taken switch
          • Branch history table
              The first three approaches are static: they do not depend on the execution his-
       tory up to the time of the conditional branch instruction. The latter two approaches
       are dynamic: They depend on the execution history.
              The first two approaches are the simplest. These either always assume that the
       branch will not be taken and continue to fetch instructions in sequence, or they
       always assume that the branch will be taken and always fetch from the branch tar-
       get. The predict-never-taken approach is the most popular of all the branch predic-
       tion methods.
              Studies analyzing program behavior have shown that conditional branches are
       taken more than 50% of the time [LILJ88], and so if the cost of prefetching from
       either path is the same, then always prefetching from the branch target address
       should give better performance than always prefetching from the sequential path.
       However, in a paged machine, prefetching the branch target is more likely to cause
       a page fault than prefetching the next instruction in sequence, and so this perfor-
       mance penalty should be taken into account. An avoidance mechanism may be em-
       ployed to reduce this penalty.
              The final static approach makes the decision based on the opcode of the
       branch instruction. The processor assumes that the branch will be taken for certain
       branch opcodes and not for others. [LILJ88] reports success rates of greater than
       75% with this strategy.
              Dynamic branch strategies attempt to improve the accuracy of prediction by
       recording the history of conditional branch instructions in a program. For example,
       one or more bits can be associated with each conditional branch instruction that re-
       flect the recent history of the instruction. These bits are referred to as a taken/not
       taken switch that directs the processor to make a particular decision the next time
       the instruction is encountered. Typically, these history bits are not associated with
       the instruction in main memory. Rather, they are kept in temporary high-speed stor-
       age. One possibility is to associate these bits with any conditional branch instruction
       that is in a cache. When the instruction is replaced in the cache, its history is lost. An-
       other possibility is to maintain a small table for recently executed branch instruc-
       tions with one or more history bits in each entry. The processor could access the
       table associatively, like a cache, or by using the low-order bits of the branch instruc-
       tion’s address.
              With a single bit, all that can be recorded is whether the last execution of this
       instruction resulted in a branch or not. A shortcoming of using a single bit appears
       in the case of a conditional branch instruction that is almost always taken, such as a
       loop instruction. With only one bit of history, an error in prediction will occur twice
       for each use of the loop: once on entering the loop, and once on exiting.
              If two bits are used, they can be used to record the result of the last two instances
       of the execution of the associated instruction, or to record a state in some other fash-
       ion. Figure 12.18 shows a typical approach (see Problem 12.13 for other possibilities).
       Assume that the algorithm starts at the upper-left-hand corner of the flowchart. As
       long as each succeeding conditional branch instruction that is encountered is taken,
```


## PDF page 480

```text
                           Read next                       Read next
                          conditional                     conditional
                          branch instr                    branch instr



                          Predict taken                 Predict not taken




                    Yes      Branch                No        Branch
                             taken?                          taken?

                           No                              Yes

                           Read next                       Read next
                          conditional                     conditional
                          branch instr                    branch instr



                          Predict taken                 Predict not taken




                    Yes      Branch       No       No        Branch
                             taken?                          taken?

                                                           Yes

                  Figure 12.18 Branch Prediction Flowchart


the decision process predicts that the next branch will be taken. If a single predic-
tion is wrong, the algorithm continues to predict that the next branch is taken. Only
if two successive branches are not taken does the algorithm shift to the right-hand
side of the flowchart. Subsequently, the algorithm will predict that branches are not
taken until two branches in a row are taken. Thus, the algorithm requires two con-
secutive wrong predictions to change the prediction decision.
      The decision process can be represented more compactly by a finite-state ma-
chine, shown in Figure 12.19. The finite-state machine representation is commonly
used in the literature.
      The use of history bits, as just described, has one drawback: If the decision is
made to take the branch, the target instruction cannot be fetched until the target ad-
dress, which is an operand in the conditional branch instruction, is decoded. Greater
efficiency could be achieved if the instruction fetch could be initiated as soon as the
branch decision is made. For this purpose, more information must be saved, in what
is known as a branch target buffer, or a branch history table.
      The branch history table is a small cache memory associated with the instruc-
tion fetch stage of the pipeline. Each entry in the table consists of three elements:
the address of a branch instruction, some number of history bits that record the
state of use of that instruction, and information about the target instruction. In
```


## PDF page 481

```text
                                               Not taken
                  Taken        Predict                         Predict
                                taken                           taken
                                                Taken




                                                                Not taken
                                Taken
                                               Not taken
                               Predict                         Predict      Not taken
                              not taken                       not taken
                                                Taken

                  Figure 12.19 Branch Prediction State Diagram



       most proposals and implementations, this third field contains the address of the tar-
       get instruction. Another possibility is for the third field to actually contain the tar-
       get instruction. The trade-off is clear: Storing the target address yields a smaller
       table but a greater instruction fetch time compared with storing the target instruc-
       tion [RECH98].
             Figure 12.20 contrasts this scheme with a predict-never-taken strategy. With
       the former strategy, the instruction fetch stage always fetches the next sequential ad-
       dress. If a branch is taken, some logic in the processor detects this and instructs that
       the next instruction be fetched from the target address (in addition to flushing the
       pipeline). The branch history table is treated as a cache. Each prefetch triggers a
       lookup in the branch history table. If no match is found, the next sequential address
       is used for the fetch. If a match is found, a prediction is made based on the state of
       the instruction: Either the next sequential address or the branch target address is
       fed to the select logic.
             When the branch instruction is executed, the execute stage signals the branch
       history table logic with the result. The state of the instruction is updated to reflect a
       correct or incorrect prediction. If the prediction is incorrect, the select logic is redi-
       rected to the correct address for the next fetch. When a conditional branch instruc-
       tion is encountered that is not in the table, it is added to the table and one of the
       existing entries is discarded, using one of the cache replacement algorithms dis-
       cussed in Chapter 4.
             A refined of the branch history approach is referred to as two-level or correlation-
       based branch history [YEH91]. This approach is based on the assumption that
       whereas in loop-closing branches, the past history of a particular branch instruction
       is a good predictor of future behavior, with more complex control-flow structures,
       the direction of a branch is frequently correlated with the direction of related
       branches. An example is an if-then-else or case structure. There are a number of
       strategies possible. Typically, recent global branch history (i.e., the history of the
```


## PDF page 482

```text
                           Next sequential
                              address




                                                              Select
                                                                       Memory


                           Branch miss
          E                 handling
                          (a) Predict never taken strategy



                                        Next sequential
                                           address
        IPFAR              Branch
                         instruction    Target
                           address      address     State




                                                                         Select
                Lookup
                                                                                  Memory




              Add new                                                     IPFAR  instruction
               entry                                                      prefix address register
                               •            •         •
                               •            •         •
                               •            •         •
                Update
                 state




                           Branch miss            Redirect
                            handling

          E

                          (b) Branch history table strategy

     Figure 12.20    Dealing with Branches



most recent branches not just of this branch instruction) is used in addition to the
history of the current branch instruction. The general structure is defined as an
(m, n) correlator, which uses the behavior of the last m branches to choose from 2m
n-bit branch predictors for the current branch instruction. In other words, an n-bit
history is kept for a give branch for each possible combination of branches taken by
the most recent m branches.
DELAYED BRANCH It is possible to improve pipeline performance by automatically
rearranging instructions within a program, so that branch instructions occur later
than actually desired. This intriguing approach is examined in Chapter 13.
```


## PDF page 483

```text
       Intel 80486 Pipelining
       An instructive example of an instruction pipeline is that of the Intel 80486. The
       80486 implements a five-stage pipeline:

          • Fetch: Instructions are fetched from the cache or from external memory and
            placed into one of the two 16-byte prefetch buffers. The objective of the fetch
            stage is to fill the prefetch buffers with new data as soon as the old data have
            been consumed by the instruction decoder. Because instructions are of vari-
            able length (from 1 to 11 bytes not counting prefixes), the status of the
            prefetcher relative to the other pipeline stages varies from instruction to in-
            struction. On average, about five instructions are fetched with each 16-byte
            load [CRAW90]. The fetch stage operates independently of the other stages to
            keep the prefetch buffers full.
          • Decode stage 1: All opcode and addressing-mode information is decoded in
            the D1 stage. The required information, as well as instruction-length informa-
            tion, is included in at most the first 3 bytes of the instruction. Hence, 3 bytes
            are passed to the D1 stage from the prefetch buffers. The D1 decoder can then
            direct the D2 stage to capture the rest of the instruction (displacement and im-
            mediate data), which is not involved in the D1 decoding.
          • Decode stage 2: The D2 stage expands each opcode into control signals for the
            ALU. It also controls the computation of the more complex addressing modes.
          • Execute: This stage includes ALU operations, cache access, and register up-
            date.
          • Write back: This stage, if needed, updates registers and status flags modified
            during the preceding execute stage. If the current instruction updates memory,
            the computed value is sent to the cache and to the bus-interface write buffers
            at the same time.

             With the use of two decode stages, the pipeline can sustain a throughput of
       close to one instruction per clock cycle. Complex instructions and conditional
       branches can slow down this rate.
             Figure 12.21 shows examples of the operation of the pipeline. Part a shows that
       there is no delay introduced into the pipeline when a memory access is required.
       However, as part b shows, there can be a delay for values used to compute memory
       addresses. That is, if a value is loaded from memory into a register and that register
       is then used as a base register in the next instruction, the processor will stall for one
       cycle. In this example, the processor accesses the cache in the EX stage of the first
       instruction and stores the value retrieved in the register during the WB stage. How-
       ever, the next instruction needs this register in its D2 stage. When the D2 stage lines
       up with the WB stage of the previous instruction, bypass signal paths allow the D2
       stage to have access to the same data being used by the WB stage for writing, saving
       one pipeline stage.
             Figure 12.21c illustrates the timing of a branch instruction, assuming that the
       branch is taken. The compare instruction updates condition codes in the WB stage,
       and bypass paths make this available to the EX stage of the jump instruction at the
       same time. In parallel, the processor runs a speculative fetch cycle to the target of
```


## PDF page 484

```text
           Fetch      D1       D2       EX          WB                MOV Reg1, Mem1
                    Fetch      D1       D2          EX    WB          MOV Reg1, Reg2
                             Fetch      D1          D2    EX    WB    MOV Mem2, Reg1

           (a) No data load delay in the pipeline


           Fetch     D1        D2       EX          WB           MOV Reg1, Mem1
                    Fetch      D1                   D2    EX     MOV Reg2, (Reg1)

           (b) Pointer load delay


           Fetch     D1        D2       EX          WB                       CMP Reg1, Imm
                    Fetch      D1       D2          EX                       Jcc Target
                                                Fetch     D1    D2    EX     Target

           (c) Branch instruction timing
          Figure 12.21      80486 Instruction Pipeline Examples


   the jump during the EX stage of the jump instruction. If the processor determines a
   false branch condition, it discards this prefetch and continues execution with the
   next sequential instruction (already fetched and decoded).


12.5 THE x86 PROCESSOR FAMILY

   The x86 organization has evolved dramatically over the years. In this section we ex-
   amine some of the details of the most recent processor organizations, concentrating
   on common elements in single processors. Chapter 14 looks at superscalar aspects of
   the x86, and Chapter 18 examines the multicore organization. An overview of the
   Pentium 4 processor organization is depicted in Figure 4.18.

   Register Organization
   The register organization includes the following types of registers (Table 12.2):
      • General: There are eight 32-bit general-purpose registers (see Figure 12.3c).
        These may be used for all types of x86 instructions; they can also hold operands
        for address calculations. In addition, some of these registers also serve special
        purposes. For example, string instructions use the contents of the ECX, ESI,
        and EDI registers as operands without having to reference these registers ex-
        plicitly in the instruction. As a result, a number of instructions can be encoded
        more compactly. In 64-bit mode, there are 16 64-bit general-purpose registers.
      • Segment: The six 16-bit segment registers contain segment selectors, which
        index into segment tables, as discussed in Chapter 8. The code segment (CS)
        register references the segment containing the instruction being executed. The
        stack segment (SS) register references the segment containing a user-visible
```


## PDF page 485

```text
Table 12.2 x86 Processor Registers

                                      (a) Integer Unit in 32-bit Mode
          Type              Number        Length (bits)                        Purpose

 General                       8               32            General-purpose user registers
 Segment                       6               16            Contain segment selectors
 EFLAGS                        1               32            Status and control bits
 Instruction Pointer           1               32            Instruction pointer

                                      (b) Integer Unit in 64-bit Mode
          Type              Number        Length (bits)                        Purpose

 General                       16              32            General-purpose user registers
 Segment                       6               16            Contain segment selectors
 RFLAGS                        1               64            Status and control bits
 Instruction Pointer           1               64            Instruction pointer

                                          (c) Floating-Point Unit
          Type              Number        Length (bits)                        Purpose

 Numeric                       8               80            Hold floating-point numbers
 Control                       1               16            Control bits
 Status                        1               16            Status bits
 Tag Word                      1               16            Specifies contents of numeric registers
 Instruction Pointer           1               48            Points to instruction interrupted by exception
 Data Pointer                  1               48            Points to operand interrupted by exception


                   stack. The remaining segment registers (DS, ES, FS, GS) enable the user to ref-
                   erence up to four separate data segments at a time.
                 • Flags: The 32-bit EFLAGS register contains condition codes and various
                   mode bits. In 64-bit mode, this register is extended to 64 bits and referred to as
                   RFLAGS. In the current architecture definition, the upper 32 bits of RFLAGS
                   are unused.
                 • Instruction pointer: Contains the address of the current instruction.
                   There are also registers specifically devoted to the floating-point unit:
                 • Numeric: Each register holds an extended-precision 80-bit floating-point
                   number. There are eight registers that function as a stack, with push and pop
                   operations available in the instruction set.
                 • Control: The 16-bit control register contains bits that control the operation of
                   the floating-point unit, including the type of rounding control; single, double, or
                   extended precision; and bits to enable or disable various exception conditions.
                 • Status: The 16-bit status register contains bits that reflect the current state of
                   the floating-point unit, including a 3-bit pointer to the top of the stack; condi-
                   tion codes reporting the outcome of the last operation; and exception flags.
```


## PDF page 486

```text
   • Tag word: This 16-bit register contains a 2-bit tag for each floating-point
     numeric register, which indicates the nature of the contents of the correspond-
     ing register. The four possible values are valid, zero, special (NaN, infinity, de-
     normalized), and empty. These tags enable programs to check the contents of a
     numeric register without performing complex decoding of the actual data in
     the register. For example, when a context switch is made, the processor need
     not save any floating-point registers that are empty.
     The use of most of the aforementioned registers is easily understood. Let us
elaborate briefly on several of the registers.
EFLAGS REGISTER The EFLAGS register (Figure 12.22) indicates the condition
of the processor and helps to control its operation. It includes the six condition
codes defined in Table 10.9 (carry, parity, auxiliary, zero, sign, overflow), which re-
port the results of an integer operation. In addition, there are bits in the register that
may be referred to as control bits:
   • Trap flag (TF): When set, causes an interrupt after the execution of each
     instruction. This is used for debugging.
   • Interrupt enable flag (IF): When set, the processor will recognize external
     interrupts.
   • Direction flag (DF): Determines whether string processing instructions incre-
     ment or decrement the 16-bit half-registers SI and DI (for 16-bit operations)
     or the 32-bit registers ESI and EDI (for 32-bit operations).
   • I/O privilege flag (IOPL): When set, causes the processor to generate an ex-
     ception on all accesses to I/O devices during protected-mode operation.
   • Resume flag (RF): Allows the programmer to disable debug exceptions so
     that the instruction can be restarted after a debug exception without immedi-
     ately causing another debug exception.
   • Alignment check (AC): Activates if a word or doubleword is addressed on a
     nonword or nondoubleword boundary.
   • Identification flag (ID): If this bit can be set and cleared, then this processor
     supports the processorID instruction. This instruction provides information
     about the vendor, family, and model.

  31                           21             16 15                                  0
                               I V    V   A V R     N   IO O D I T S Z     A   P     C
                                  I   I
                               D P    F   C M F     T   PL F F F F F F     F   F     F

  ID    Identification flag                  DF  Direction flag
  VIP  Virtual interrupt pending             IF  Interrupt enable flag
  VIF  Virtual interrupt flag                TF  Trap flag
  AC    Alignment check                      SF  Sign flag
  VM  Virtual 8086 mode                      ZF  Zero flag
  RF    Resume flag                          AF  Auxiliary carry flag
  NT    Nested task flag                     PF  Parity flag
  IOPL  I/O privilege level                  CF  Carry flag
  OF    Overflow flag
 Figure 12.22 Pentium II EFLAGS Register
```


## PDF page 487

```text
              In addition, there are 4 bits that relate to operating mode. The Nested Task
        (NT) flag indicates that the current task is nested within another task in protected-
        mode operation. The Virtual Mode (VM) bit allows the programmer to enable or
        disable virtual 8086 mode, which determines whether the processor runs as an 8086
        machine. The Virtual Interrupt Flag (VIF) and Virtual Interrupt Pending (VIP) flag
        are used in a multitasking environment.
        CONTROL REGISTERS The x86 employs four control registers (register CR1 is un-
        used) to control various aspects of processor operation (Figure 12.23). All of the regis-
        ters except CR0 are either 32 bits or 64 bits long, depending on whether the
        implementation supports the x86 64-bit architecture. The CR0 register contains system

                          OSXSAVE            OSXMMEXCPT                   OSFXSR
 (63)
  31 30 29 28 27 26 25 24 23 22 21 20 19 18 17 16 15 14 13 12 11 10 9   8 7 6 5 4 3 2 1 0
                                                     S V                P P M P P   T P V
                                                     M M                C G C A S D S V M        CR4
                                                     X X                E E E E E E D I E
                                                     E E
                                                                                 P P
                      Page-directory base                                        C W             CR3
                                                                                 D T             (PDBR)


                                        Page-fault linear address                                CR2



                                                                                                 CR1


 31 30 29 28 27 26 25 24 23 22 21 20 19 18 17 16 15 14 13 12 11 10 9 8 7 6 5 4 3 2 1 0

 P C N                                      A    W                            N E T E M P        CR0
 G D W                                      M    P                            E T S M P E



 Shaded area indicates reserved bits.

 OSXSAVE    =          XSAVE enable bit                             PCD =   Page-level cache disable
 SMXE       =          Enable safer mode extensions                 PWT =   Page-level writes transparent
 VMXE       =          Enable virtual machine extensions            PG =    Paging
 OSXMMEXCPT =          Support unmasked SIMD FP exceptions          CD =    Cache disable
 OSFXSR     =          Support FXSAVE, FXSTOR                       NW =    Not write through
 PCE        =          Performance counter enable                   AM =    Alignment mask
 PGE        =          Page global enable                           WP =    Write protect
 MCE        =          Machine check enable                         NE =    Numeric error
 PAE        =          Physical address extension                   ET =    Extension type
 PSE        =          Page size extensions                         TS =    Task switched
 DE         =          Debug extensions                             EM =    Emulation
 TSD        =          Time stamp disable                           MP =    Monitor coprocessor
 PVI        =          Protected mode virtual interrupt             PE =    Protection enable
 VME        =          Virtual 8086 mode extensions
 Figure 12.23 x86 Control Registers
```


## PDF page 488

```text
control flags, which control modes or indicate states that apply generally to the proces-
sor rather than to the execution of an individual task. The flags are are as follows:
   • Protection Enable (PE): Enable/disable protected mode of operation.
   • Monitor Coprocessor (MP): Only of interest when running programs from
     earlier machines on the x86; it relates to the presence of an arithmetic
     coprocessor.
   • Emulation (EM): Set when the processor does not have a floating-point unit,
     and causes an interrupt when an attempt is made to execute floating-point in-
     structions.
   • Task Switched (TS): Indicates that the processor has switched tasks.
   • Extension Type (ET): Not used on the Pentium and later machines; used to in-
     dicate support of math coprocessor instructions on earlier machines.
   • Numeric Error (NE): Enables the standard mechanism for reporting floating-
     point errors on external bus lines.
   • Write Protect (WP): When this bit is clear, read-only user-level pages can be
     written by a supervisor process. This feature is useful for supporting process
     creation in some operating systems.
   • Alignment Mask (AM): Enables/disables alignment checking.
   • Not Write Through (NW): Selects mode of operation of the data cache. When
     this bit is set, the data cache is inhibited from cache write-through operations.
   • Cache Disable (CD): Enables/disables the internal cache fill mechanism.
   • Paging (PG): Enables/disables paging.
      When paging is enabled, the CR2 and CR3 registers are valid. The CR2 regis-
ter holds the 32-bit linear address of the last page accessed before a page fault inter-
rupt. The leftmost 20 bits of CR3 hold the 20 most significant bits of the base address
of the page directory; the remainder of the address contains zeros. Two bits of CR3
are used to drive pins that control the operation of an external cache. The page-level
cache disable (PCD) enables or disables the external cache, and the page-level
writes transparent (PWT) bit controls write through in the external cache.
      Nine additional control bits are defined in CR4:
   • Virtual-8086 Mode Extension (VME): Enables support for the virtual inter-
     rupt flag in virtual-8086 mode.
   • Protected-mode Virtual Interrupts (PVI): Enables support for the virtual in-
     terrupt flag in protected mode.
   • Time Stamp Disable (TSD): Disables the read from time stamp counter
     (RDTSC) instruction, which is used for debugging purposes.
   • Debugging Extensions (DE): Enables I/O breakpoints; this allows the proces-
     sor to interrupt on I/O reads and writes.
   • Page Size Extensions (PSE): Enables large page sizes (2 or 4-MByte pages)
     when set; restricts pages to 4 KBytes when clear.
   • Physical Address Extension (PAE): Enables address lines A35 through A32
     whenever a special new addressing mode, controlled by the PSE, is enabled.
```


## PDF page 489

```text
          • Machine Check Enable (MCE): Enables the machine check interrupt, which
            occurs when a data parity error occurs during a read bus cycle or when a bus
            cycle is not successfully completed.
          • Page Global Enable (PGE): Enables the use of global pages. When PGE = 1
            and a task switch is performed, all of the TLB entries are flushed with the ex-
            ception of those marked global.
          • Performance Counter Enable (PCE): Enables the execution of the RDPMC
            (read performance counter) instruction at any privilege level. Two perfor-
            mance counters are used to measure the duration of a specific event type and
            the number of occurrences of a specific event type.
       MMX REGISTERS Recall from Section 10.3 that the x86 MMX capability makes
       use of several 64-bit data types. The MMX instructions make use of 3-bit register ad-
       dress fields, so that eight MMX registers are supported. In fact, the processor does
       not include specific MMX registers. Rather, the processor uses an aliasing technique
       (Figure 12.24). The existing floating-point registers are used to store MMX values.
       Specifically, the low-order 64 bits (mantissa) of each floating-point register are used
       to form the eight MMX registers. Thus, the older 32-bit x86 architecture is easily ex-
       tended to support the MMX capability. Some key characteristics of the MMX use of
       these registers are as follows:
          • Recall that the floating-point registers are treated as a stack for floating-point
            operations. For MMX operations, these same registers are accessed directly.
          • The first time that an MMX instruction is executed after any floating-point op-
            erations, the FP tag word is marked valid. This reflects the change from stack
            operation to direct register addressing.

                         Floating-point
                               tag                        Floating-point registers
                                                     79     63                       0
                            00
                            00
                            00
                            00
                                          63                      0
                            00                     MM7
                            00                     MM6
                            00                     MM5
                            00                     MM4
                                                   MM3
                                                   MM2
                                                   MM1
                                                   MM0

                                               MMX registers
                         Figure 12.24 Mapping of MMX Registers to
                         Floating-Point Registers
```


## PDF page 490

```text
   • The EMMS (Empty MMX State) instruction sets bits of the FP tag word to in-
     dicate that all registers are empty. It is important that the programmer insert
     this instruction at the end of an MMX code block so that subsequent floating-
     point operations function properly.
   • When a value is written to an MMX register, bits [79:64] of the corresponding
     FP register (sign and exponent bits) are set to all ones. This sets the value in
     the FP register to NaN (not a number) or infinity when viewed as a floating-
     point value. This ensures that an MMX data value will not look like a valid
     floating-point value.

Interrupt Processing
Interrupt processing within a processor is a facility provided to support the operat-
ing system. It allows an application program to be suspended, in order that a variety
of interrupt conditions can be serviced and later resumed.
INTERRUPTS AND EXCEPTIONS Two classes of events cause the x86 to suspend ex-
ecution of the current instruction stream and respond to the event: interrupts and ex-
ceptions. In both cases, the processor saves the context of the current process and
transfers to a predefined routine to service the condition. An interrupt is generated by
a signal from hardware, and it may occur at random times during the execution of a
program.An exception is generated from software, and it is provoked by the execution
of an instruction. There are two sources of interrupts and two sources of exceptions:
  1. Interrupts
     • Maskable interrupts: Received on the processor’s INTR pin. The processor
       does not recognize a maskable interrupt unless the interrupt enable flag
       (IF) is set.
     • Nonmaskable interrupts: Received on the processor’s NMI pin. Recogni-
       tion of such interrupts cannot be prevented.
  2. Exceptions
     • Processor-detected exceptions: Results when the processor encounters an
       error while attempting to execute an instruction.
     • Programmed exceptions: These are instructions that generate an exception
       (e.g., INTO, INT3, INT, and BOUND).
INTERRUPT VECTOR TABLE Interrupt processing on the x86 uses the interrupt vec-
tor table. Every type of interrupt is assigned a number, and this number is used to
index into the interrupt vector table. This table contains 256 32-bit interrupt vectors,
which is the address (segment and offset) of the interrupt service routine for that in-
terrupt number.
      Table 12.3 shows the assignment of numbers in the interrupt vector table;
shaded entries represent interrupts, while nonshaded entries are exceptions. The
NMI hardware interrupt is type 2. INTR hardware interrupts are assigned numbers
in the range of 32 to 255; when an INTR interrupt is generated, it must be accompa-
nied on the bus with the interrupt vector number for this interrupt. The remaining
vector numbers are used for exceptions.
```


## PDF page 491

```text
Table 12.3 x86 Exception and Interrupt Vector Table

 Vector Number                                                Description

        0                Divide error; division overflow or division by zero
        1                Debug exception; includes various faults and traps related to debugging

        2                NMI pin interrupt; signal on NMI pin

        3                Breakpoint; caused by INT 3 instruction, which is a 1-byte instruction useful for
                         debugging
        4                INTO-detected overflow; occurs when the processor executes INTO with the OF
                         flag set
        5                BOUND range exceeded; the BOUND instruction compares a register with
                         boundaries stored in memory and generates an interrupt if the contents of the
                         register is out of bounds.
        6                Undefined opcode
        7                Device not available; attempt to use ESC or WAIT instruction fails due to lack of
                         external device
        8                Double fault; two interrupts occur during the same instruction and cannot be handled
                         serially
        9                Reserved
        10               Invalid task state segment; segment describing a requested task is not initialized or
                         not valid
        11               Segment not present; required segment not present
        12               Stack fault; limit of stack segment exceeded or stack segment not present
        13               General protection; protection violation that does not cause another exception
                         (e.g., writing to a read-only segment)
        14               Page fault
        15               Reserved
        16               Floating-point error; generated by a floating-point arithmetic instruction
        17               Alignment check; access to a word stored at an odd byte address or a doubleword
                         stored at an address not a multiple of 4
        18               Machine check; model specific
      19–31              Reserved

      32–255             User interrupt vectors; provided when INTR signal is activated

 Unshaded: exceptions
 Shaded: interrupts


              If more than one exception or interrupt is pending, the processor services
        them in a predictable order. The location of vector numbers within the table does
        not reflect priority. Instead, priority among exceptions and interrupts is organized
        into five classes. In descending order of priority, these are
               • Class 1: Traps on the previous instruction (vector number 1)
               • Class 2: External interrupts (2, 32–255)
               • Class 3: Faults from fetching next instruction (3, 14)
               • Class 4: Faults from decoding the next instruction (6, 7)
               • Class 5: Faults on executing an instruction (0, 4, 5, 8, 10–14, 16, 17)
```


## PDF page 492

```text
   INTERRUPT HANDLING Just as with a transfer of execution using a CALL instruc-
   tion, a transfer to an interrupt-handling routine uses the system stack to store the
   processor state. When an interrupt occurs and is recognized by the processor, a
   sequence of events takes place:
     1. If the transfer involves a change of privilege level, then the current stack seg-
        ment register and the current extended stack pointer (ESP) register are pushed
        onto the stack.
     2. The current value of the EFLAGS register is pushed onto the stack.
     3. Both the interrupt (IF) and trap (TF) flags are cleared. This disables INTR in-
        terrupts and the trap or single-step feature.
     4. The current code segment (CS) pointer and the current instruction pointer (IP
        or EIP) are pushed onto the stack.
     5. If the interrupt is accompanied by an error code, then the error code is pushed
        onto the stack.
     6. The interrupt vector contents are fetched and loaded into the CS and IP or
        EIP registers. Execution continues from the interrupt service routine.
         To return from an interrupt, the interrupt service routine executes an IRET
   instruction. This causes all of the values saved on the stack to be restored; execution
   resumes from the point of the interrupt.


12.6 THE ARM PROCESSOR

   In this section, we look at some of the key elements of the ARM architecture and
   organization. We defer a discussion of more complex aspects of organization and
   pipelining until Chapter 14. For the discussion in this section and in Chapter 14, it is
   useful to keep in mind key characteristics of the ARM architecture. ARM is primar-
   ily a RISC system with the following notable attributes:
      • A moderate array of uniform registers, more than are found on some CISC
        systems but fewer than are found on many RISC systems.
      • A load/store model of data processing, in which operations only perform on
        operands in registers and not directly in memory. All data must be loaded into
        registers before an operation can be performed; the result can then be used for
        further processing or stored into memory.
      • A uniform fixed-length instruction of 32 bits for the standard set and 16 bits
        for the Thumb instruction set.
      • To make each data processing instruction more flexible, either a shift or rota-
        tion can preprocess one of the source registers. To efficiently support this
        feature, there are separate arithmetic logic unit (ALU) and shifter units.
      • A small number of addressing modes with all load/store addressees deter-
        mined from registers and instruction fields. Indirect or indexed addressing
        involving values in memory are not used.
      • Auto-increment and auto-decrement addressing modes are used to improve
        the operation of program loops.
```


## PDF page 493

```text
          • Conditional execution of instructions minimizes the need for conditional branch
            instructions, thereby improving pipeline efficiency, because pipeline flushing
            is reduced.

       Processor Organization
       The ARM processor organization varies substantially from one implementation to
       the next, particularly when based on different versions of the ARM architecture.
       However, it is useful for the discussion in this section to present a simplified, generic
       ARM organization, which is illustrated in Figure 12.25. In this figure, the arrows indi-
       cate the flow of data. Each box represents a functional hardware unit or a storage unit.
              Data are exchanged with the processor from external memory through a data
       bus. The value transferred is either a data item, as a result of a load or store instruc-
       tion, or an instruction fetch. Fetched instructions pass through an instruction decoder
       before execution, under control of a control unit.The latter includes pipeline logic and



                                External memory (cache, main memory)




                    Memory address register                  Memory buffer register



                                                                   Sign
                                              Incrementer
               R15 (PC)                                           extend



              Rd
                                      User Register File (R0 - R15)

                       Rn        Rm                       Acc


                                                                            Instruction register

                                   Barrel
                                   shifter
                                                                                Instruction
                                                                                  decoder


                                               Multiply/
                             ALU
                                              accumulate
                                                                                  Control
                                                                                   unit
                                                                                  CPSR



            Figure 12.25 Simplified ARM Organization
```


## PDF page 494

```text
provides control signals (not shown) to all the hardware elements of the processor.
Data items are placed in the register file, consisting of a set of 32-bit registers. Byte or
halfword items treated as twos-complement numbers are sign-extended to 32 bits.
      ARM data processing instructions typically have two source registers, Rn and
Rm, and a single result or destination register, Rd. The source register values feed
into the ALU or a separate multiply unit that makes use of an additional register to
accumulate partial results. The ARM processor also includes a hardware unit that
can shift or rotate the Rm value before it enters the ALU. This shift or rotate occurs
within the cycle time of the instruction and increases the power and flexibility of
many data processing operations.
      The results of an operation are fed back to the destination register. Load/store
instructions may also use the output of the arithmetic units to generate the memory
address for a load or store.

Processor Modes
It is quite common for a processor to support only a small number of processor
modes. For example, many operating systems make use of just two modes: a user
mode and a kernel mode, with the latter mode used to execute privileged system
software. In contrast, the ARM architecture provides a flexible foundation for oper-
ating systems to enforce a variety of protection policies.
      The ARM architecture supports seven execution modes. Most application pro-
grams execute in user mode. While the processor is in user mode, the program being
executed is unable to access protected system resources or to change mode, other
than by causing an exception to occur.
      The remaining six execution modes are referred to as privileged modes. These
modes are used to run system software. There are two principal advantages to defin-
ing so many different privileged modes: (1) The OS can tailor the use of system soft-
ware to a variety of circumstances, and (2) certain registers are dedicated for use for
each of the privileged modes, allows swifter changes in context.
      The exception modes have full access to system resources and can change
modes freely. Five of these modes are known as exception modes. These are entered
when specific exceptions occur. Each of these modes has some dedicated registers
that substitute for some of the user mode registers, and which are used to avoid cor-
rupting User mode state information when the exception occurs. The exception
modes are as follows:
   • Supervisor mode: Usually what the OS runs in. It is entered when the processor
     encounters a software interrupt instruction. Software interrupts are a standard
     way to invoke operating system services on ARM.
   • Abort mode: Entered in response to memory faults.
   • Undefined mode: Entered when the processor attempts to execute an instruc-
     tion that is supported neither by the main integer core nor by one of the
     coprocessors.
   • Fast interrupt mode: Entered whenever the processor receives an interrupt
     signal from the designated fast interrupt source. A fast interrupt cannot be in-
     terrupted, but a fast interrupt may interrupt a normal interrupt.
```


## PDF page 495

```text
          • Interrupt mode: Entered whenever the processor receives an interrupt signal
            from any other interrupt source (other than fast interrupt). An interrupt may
            only be interrupted by a fast interrupt.
             The remaining privileged mode is the System mode. This mode is not entered
       by any exception and uses the same registers available in User mode. The System
       mode is used for running certain privileged operating system tasks. System mode
       tasks may be interrupted by any of the five exception categories.


       Register Organization
       Figure 12.26 depicts the user-visible registers for the ARM. The ARM processor has
       a total of 37 32-bit registers, classified as follows:
          • Thirty-one registers referred to in the ARM manual as general-purpose regis-
            ters. In fact, some of these, such as the program counters, have special purposes.
          • Six program status registers.
             Registers are arranged in partially overlapping banks, with the current proces-
       sor mode determining which bank is available. At any time, sixteen numbered regis-
       ters and one or two program status registers are visible, for a total of 17 or 18
       software-visible registers. Figure 12.26 is interpreted as follows:
          • Registers R0 through R7, register R15 (the program counter) and the current
            program status register (CPSR) are visible in and shared by all modes.
          • Registers R8 through R12 are shared by all modes except fast interrupt, which
            has its own dedicated registers R8_fiq through R12_fiq.
          • All the exception modes have their own versions of registers R13 and R14.
          • All the exception modes have a dedicated saved program status register (SPSR)

       GENERAL-PURPOSE REGISTERS Register R13 is normally used as a stack pointer
       and is also known as the SP. Because each exception mode has a separate R13, each
       exception mode can have its own dedicated program stack. R14 is known as the link
       register (LR) and is used to hold subroutine return addresses and exception mode
       returns. Register R15 is the program counter (PC).

       PROGRAM STATUS REGISTERS The CPSR is accessible in all processor modes.
       Each exception mode also has a dedicated SPSR that is used to preserve the value
       of the CPSR when the associated exception occurs.
             The 16 most significant bits of the CPSR contain user flags visible in User
       mode, and which can be used to affect the operation of a program (Figure 12.27).
       These are as follows:
          • Condition code flags: The N, Z, C and V flags, which are discussed in Chapter 10.
          • Q flag: used to indicate whether overflow and/or saturation has occurred in
            some SIMD-oriented instructions.
          • J bit: indicates the use of special 8-bit instructions, known as Jazelle instruc-
            tions, which are beyond the scope of our discussion.
```


## PDF page 496

```text
                                                   Modes
                                                  Privileged modes
                                                           Exception modes
  User         System       Supervisor         Abort         Undefined        Interrupt       Fast interrupt

   R0            R0              R0              R0              R0               R0                R0
   R1            R1              R1              R1              R1               R1                R1
   R2            R2              R2              R2              R2               R2                R2
   R3            R3              R3              R3              R3               R3                R3
   R4            R4              R4              R4              R4               R4                R4
   R5            R5              R5              R5              R5               R5                R5
   R6            R6              R6              R6              R6               R6                R6
   R7            R7              R7              R7              R7               R7                R7
   R8            R8              R8              R8              R8               R8              R8_fiq
   R9            R9              R9              R9              R9               R9              R9_fiq
  R10            R10            R10              R10             R10             R10              R10_fiq
  R11            R11            R11              R11             R11             R11              R11_fiq
  R12            R12            R12              R12             R12             R12              R12_fiq
 R13(SP)       R13(SP)        R13_svc         R13_abt         R13_und          R13_irq            R13_fiq
 R14(LR)       R14(LR)        R14_svc         R14_abt         R14_und          R14_irq            R14_fiq
 R15(PC)       R15(PC)        R15(PC)         R15(PC)         R15(PC)          R15(PC)           R15(PC)


 CPSR           CPSR           CPSR             CPSR            CPSR            CPSR              CPSR
                             SPSR_svc         SPSR_abt       SPSR_und          SPSR_irq          SPSR_fiq

 Shading indicates that the normal register used by User or System mode has been replaced by an alternative
 register specific to the exception mode.
 SP = stack pointer                CPSR = current program status register
 LR = link register                SPSR = saved program status register
 PC = program counter
Figure 12.26 ARM Register Organization



              • GE[3:0] bits: SIMD instructions use bits[19:16] as Greater than or Equal (GE)
                flags for individual bytes or halfwords of the result.
                The 16 least significant bits of the CPSR contain system control flags that can
           only be altered when the processor is in a privileged mode. The fields are as follows:
              • E bit: Controls load and store endianness for data; ignored for instruction fetches.
              • Interrupt disable bits: The A bit disables imprecise data aborts when set; the I bit
                disables IRQ interrupts when set; and the F bit disables FIQ interrupts when set.
              • T bit: Indicates whether instructions should be interpreted as normal ARM in-
                structions or Thumb instructions.
              • Mode bits: Indicates the processor mode
```


## PDF page 497

```text
                   31 30 29 28 27 26 25 24 23 22 21 20 19 18 17 16 15 14 13 12 11 10 9 8 7 6 5 4 3 2 1 0
                   N Z C V Q Res J Reserved          GE[3:0]     Reserved       E A I F T          M[4:0]



                                     User flags                             System control flags

                   Figure 12.27 Format of ARM CPSR and SPSR

          Interrupt Processing
          As with any processor, the ARM includes a facility that enables the processor to in-
          terrupt the currently executing program to deal with exception conditions. Exceptions
          are generated by internal and external sources to cause the processor to handle an
          event. The processor state just before handling the exception is normally preserved
          so that the original program can be resumed when the exception routine has com-
          pleted. More than one exception can arise at the same time. The ARM architecture
          supports seven types of exception. Table 12.4 lists the types of exception and the

Table 12.4 ARM Interrupt Vector

                                                  Normal entry
   Exception type                Mode               address                           Description
 Reset                         Supervisor          0x00000000        Occurs when the system is initialized.
 Data abort                    Abort               0x00000010        Occurs when an invalid memory address
                                                                     has been accessed, such as if there is no
                                                                     physical memory for an address or the
                                                                     correct access permission is lacking.
 FIQ (fast interrupt)          FIQ                 0x0000001C        Occurs when an external device asserts
                                                                     the FIQ pin on the processor. An inter-
                                                                     rupt cannot be interrupted except by an
                                                                     FIQ. FIQ is designed to support a data
                                                                     transfer or channel process, and has suffi-
                                                                     cient private registers to remove the need
                                                                     for register saving in such applications,
                                                                     therefore minimizing the overhead of
                                                                     context switching. A fast interrupt cannot
                                                                     be interrupted.
 IRQ (interrupt)               IRQ                 0x00000018        Occurs when an external device asserts
                                                                     the IRQ pin on the processor. An interrupt
                                                                     cannot be interrupted except by an FIQ.
 Prefetch abort                Abort               0x0000000C        Occurs when an attempt to fetch an in-
                                                                     struction results in a memory fault. The
                                                                     exception is raised when the instruction
                                                                     enters the execute stage of the pipeline.
 Undefined instructions        Undefined           0x00000004        Occurs when an instruction not in the in-
                                                                     struction set reaches the execute stage of
                                                                     the pipeline.
 Software interrupt            Supervisor          0x00000008        Generally used to allow user mode pro-
                                                                     grams to call the OS. The user program
                                                                     executes a SWI instruction with an argu-
                                                                     ment that identifies the function the user
                                                                     wishes to perform.
```


## PDF page 498

```text
   processor mode that is used to process each type. When an exception occurs, execu-
   tion is forced from a fixed memory address corresponding to the type of exception.
   These fixed addresses are called the exception vectors.
         If more than one interrupt is outstanding, they are handled in priority order.
   Table 12.4 lists the exceptions in priority order, highest to lowest.
         When an exception occurs, the processor halts execution after the current instruc-
   tion.The state of the processor is preserved in the SPSR that corresponds to the type of
   exception, so that the original program can be resumed when the exception routine has
   completed. The address of the instruction the processor was just about to execute is
   placed in the link register of the appropriate processor mode. To return after handling
   the exception, the SPSR is moved into the CPSR and R14 is moved into the PC.


12.7 RECOMMENDED READING

   [PATT01] and [MOSH01] provide excellent coverage of the pipelining issues discussed in this
   chapter. [HENN91] contains a detailed discussions of pipelining. [SOHI90] provides an ex-
   cellent, detailed discussion of the hardware design issues involved in an instruction pipeline.
   [RAMA77] is a classic paper on the subject still well worth reading.
          [EVER01] examines the evolution of branch prediction strategies. [CRAG92] is a de-
   tailed study of branch prediction in instruction pipelines. [DUBE91] and [LILJ88] examine
   various branch prediction strategies that can be used to enhance the performance of instruc-
   tion pipelining. [KAEL91] examines the difficulty introduced into branch prediction by in-
   structions whose target address is variable.
          [BREY09] provides good coverage of interrupt processing on the x86. [FOG08b] pro-
   vides a detailed discussion of pipeline architecture for the x86 family.


    BREY09 Brey, B. The Intel Microprocessors: 8086/8066, 80186/80188, 80286, 80386,
         80486, Pentium, Pentium Pro Processor, Pentium II, Pentium III, Pentium 4 and
         Core2 with 64-bit Extensions. Upper Saddle River, NJ: Prentice Hall, 2009.
    CRAG92 Cragon, H. Branch Strategy Taxonomy and Performance Models. Los Alamitos,
         CA: IEEE Computer Society Press, 1992.
    DUBE91 Dubey, P., and Flynn, M. “Branch Strategies: Modeling and Optimization.”
         IEEE Transactions on Computers, October 1991.
    EVER01 Evers, M., and Yeh,T.“Understanding Branches and Designing Branch Predictors
         for High-Performance Microprocessors.” Proceedings of the IEEE, November 2001.
    FOG08b Fog, A. The Microarchitecture of Intel and AMD CPUs. Copenhagen University
         College of Engineering, 2008. www.agner.org/optimize/
    HENN91 Hennessy, J., and Jouppi, N. “Computer Technology and Architecture: An
         Evolving Interaction.” Computer, September 1991.
    KAEL91 Kaeli, D., and Emma, P. “Branch History Table Prediction of Moving Target
         Branches Due to Subroutine Returns.” Proceedings, 18th Annual International Sym-
         posium on Computer Architecture, May 1991.
    LILJ88 Lilja, D. “Reducing the Branch Penalty in Pipelined Processors.” Computer, July
         1988.
    MOSH01 Moshovos, A., and Sohi, G. “Microarchitectural Innovations: Boosting Micro-
         processor Performance Beyond Semiconductor Technology Scaling.” Proceedings
         of the IEEE, November 2001.
```


## PDF page 499

```text
         PATT01 Patt, Y. “Requirements, Bottlenecks, and Good Fortune: Agents for Micro-
             processor Evolution.” Proceedings of the IEEE, November 2001.
         RAMA77 Ramamoorthy, C. “Pipeline Architecture.” Computing Surveys, March 1977.
         SOHI90 Sohi, G. “Instruction Issue Logic for High-Performance Interruptable, Multiple
             Functional Unit, Pipelined Computers.” IEEE Transactions on Computers, March 1990.




 12.8 KEY TERMS, REVIEW QUESTIONS, AND PROBLEMS

Key Terms

 branch prediction                 flag                                instruction prefetch
 condition code                    instruction cycle                   program status word (PSW)
 delayed branch                    instruction pipeline



        Review Questions
         12.1   What general roles are performed by processor registers?
         12.2   What categories of data are commonly supported by user-visible registers?
         12.3   What is the function of condition codes?
         12.4   What is a program status word?
         12.5   Why is a two-stage instruction pipeline unlikely to cut the instruction cycle time in
                half, compared with the use of no pipeline?
         12.6   List and briefly explain various ways in which an instruction pipeline can deal with
                conditional branch instructions.
         12.7   How are history bits used for branch prediction?



        Problems
         12.1   a. If the last operation performed on a computer with an 8-bit word was an addition
                   in which the two operands were 00000010 and 00000011, what would be the value
                   of the following flags?
                   • Carry
                   • Zero
                   • Overflow
                   • Sign
                   • Even Parity
                   • Half-Carry
                b. Repeat for the addition of - 1 (twos complement) and +1.
         12.2   Repeat Problem 12.1 for the operation A - B, where A contains 11110000 and B
                contains 0010100.
         12.3   A microprocessor is clocked at a rate of 5 GHz.
                a. How long is a clock cycle?
                b. What is the duration of a particular type of machine instruction consisting of three
                   clock cycles?
         12.4   A microprocessor provides an instruction capable of moving a string of bytes from
                one area of memory to another. The fetching and initial decoding of the instruction
```


## PDF page 500

```text
        takes 10 clock cycles. Thereafter, it takes 15 clock cycles to transfer each byte. The mi-
        croprocessor is clocked at a rate of 10 GHz.
        a. Determine the length of the instruction cycle for the case of a string of 64 bytes.
        b. What is the worst-case delay for acknowledging an interrupt if the instruction is
            noninterruptible?
        c. Repeat part (b) assuming the instruction can be interrupted at the beginning of
            each byte transfer.
 12.5   The Intel 8088 consists of a bus interface unit (BIU) and an execution unit (EU),
        which form a 2-stage pipeline. The BIU fetches instructions into a 4-byte instruction
        queue. The BIU also participates in address calculations, fetches operands, and writes
        results in memory as requested by the EU. If no such requests are outstanding and the
        bus is free, the BIU fills any vacancies in the instruction queue. When the EU com-
        pletes execution of an instruction, it passes any results to the BIU (destined for mem-
        ory or I/O) and proceeds to the next instruction.
        a. Suppose the tasks performed by the BIU and EU take about equal time. By what
            factor does pipelining improve the performance of the 8088? Ignore the effect of
            branch instructions.
        b. Repeat the calculation assuming that the EU takes twice as long as the BIU.
 12.6   Assume an 8088 is executing a program in which the probability of a program jump is
        0.1. For simplicity, assume that all instructions are 2 bytes long.
        a. What fraction of instruction fetch bus cycles is wasted?
        b. Repeat if the instruction queue is 8 bytes long.
 12.7   Consider the timing diagram of Figures 12.10. Assume that there is only a two-stage
        pipeline (fetch, execute). Redraw the diagram to show how many time units are now
        needed for four instructions.
 12.8   Assume a pipeline with four stages: fetch instruction (FI), decode instruction and cal-
        culate addresses (DA), fetch operand (FO), and execute (EX). Draw a diagram simi-
        lar to Figures 12.10 for a sequence of 7 instructions, in which the third instruction is a
        branch that is taken and in which there are no data dependencies.
12.9    A pipelined processor has a clock rate of 2.5 GHz and executes a program with
        1.5 million instructions. The pipeline has five stages, and instructions are issued at
        a rate of one per clock cycle. Ignore penalties due to branch instructions and out-
        of-sequence executions.
        a. What is the speedup of this processor for this program compared to a non-
            pipelined processor, making the same assumptions used in Section 12.4?
        b. What is throughput (in MIPS) of the pipelined processor?
12.10   A nonpipelined processor has a clock rate of 2.5 GHz and an average CPI (cycles per
        instruction) of 4. An upgrade to the processor introduces a five-stage pipeline. How-
        ever, due to internal pipeline delays, such as latch delay, the clock rate of the new
        processor has to be reduced to 2 GHz.
        a. What is the speedup achieved for a typical program?
        b. What is the MIPS rate for each processor?
12.11   Consider an instruction sequence of length n that is streaming through the instruction
        pipeline. Let p be the probability of encountering a conditional or unconditional branch
        instruction, and let q be the probability that execution of a branch instruction I causes a
        jump to a nonconsecutive address. Assume that each such jump requires the pipeline to
        be cleared, destroying all ongoing instruction processing, when I emerges from the last
        stage. Revise Equations (12.1) and (12.2) to take these probabilities into account.
12.12   One limitation of the multiple-stream approach to dealing with branches in a pipeline
        is that additional branches will be encountered before the first branch is resolved.
        Suggest two additional limitations or drawbacks.
12.13   Consider the state diagrams of Figure 12.28.
        a. Describe the behavior of each.
        b. Compare these with the branch prediction state diagram in Section 12.4. Discuss
            the relative merits of each of the three approaches to branch prediction.
```


## PDF page 501

```text
      Taken                                                           Taken


                                                                                      Not taken
   Predict                      Taken            Predict             Predict                            Predict
    taken                                         taken               taken                              taken
                                                                                        Taken
      Not taken




                                                                                           n
                                 n




                                                                                        ke
                              ke




                                                                                                   n
                                          n




                                                                                     Ta
                           Ta




                                                                                                ke
                                                  Taken
                                       ke




                                                                                               ta
                                     ta




                                                                                           ot
                                  ot




                                                                                          N
                                 N




                                                                                      Not taken
   Predict                                       Predict             Predict                            Predict
    taken                    Not taken          not taken           not taken                          not taken
                                                                                        Taken



                                                 Not taken                                              Not taken
 Figure 12.28 Two Branch Prediction State Diagrams


                  12.14   The Motorola 680x0 machines include the instruction Decrement and Branch Ac-
                          cording to Condition, which has the following form:
                                     DBcc Dn, displacement
                          where cc is one of the testable conditions, Dn is a general-purpose register, and dis-
                          placement specifies the target address relative to the current address. The instruction
                          can be defined as follows:
                                        if (cc = False)
                                        then begin
                                              Dn : = (Dn) - 1;
                                              if Dn Z - 1 then PC : = (PC) + displacement end
                                        else PC : = (PC) + 2;
                          When the instruction is executed, the condition is first tested to determine whether
                          the termination condition for the loop is satisfied. If so, no operation is performed and
                          execution continues at the next instruction in sequence. If the condition is false, the
                          specified data register is decremented and checked to see if it is less than zero. If it is
                          less than zero, the loop is terminated and execution continues at the next instruction
                          in sequence. Otherwise, the program branches to the specified location. Now consider
                          the following assembly-language program fragment:
                                        AGAIN     CMPM.L         (A0) + ,(A1) +
                                                  DBNE           D1, AGAIN
                                                  NOP
                          Two strings addressed by A0 and A1 are compared for equality; the string pointers
                          are incremented with each reference. D1 initially contains the number of longwords
                          (4 bytes) to be compared.
                          a. The initial contents of the registers are A0 = $00004000, A1 = $00005000, and
                              D1 = $000000FF (the $ indicates hexadecimal notation). Memory between $4000
                              and $6000 is loaded with words $AAAA. If the foregoing program is run, specify
```


## PDF page 502

```text
Table 12.5 Branch Behavior in Sample Applications

 Occurrence of branch classes:
 Type 1: Branch                   72.5%
 Type 2: Loop control                 9.8%
 Type 3: Procedure call, return   17.7%
 Type 1 branch: where it goes                     Scientific           Commercial      Systems
 Unconditional—100% go to target                    20%                   40%            35%
 Conditional—went to target                        43.2%                 24.3%          32.5%
 Conditional—did not go to target (inline)         36.8%                 35.7%          32.5%
 Type 2 branch (all environments)
 That go to target                                  91%
 That go inline                                      9%
 Type 3 branch
 100% go to target


            the number of times the DBNE loop is executed and the contents of the three reg-
            isters when the NOP instruction is reached.
        b. Repeat (a), but now assume that memory between $4000 and $4FEE is loaded
            with $0000 and between $5000 and $6000 is loaded with $AAA.
12.15   Redraw Figures 12.19c, assuming that the conditional branch is not taken.
12.16   Table 12.5 summarizes statistics from [MACD84] concerning branch behavior for
        various classes of applications. With the exception of type 1 branch behavior, there is
        no noticeable difference among the application classes. Determine the fraction of all
        branches that go to the branch target address for the scientific environment. Repeat
        for commercial and systems environments.
12.17   Pipelining can be applied within the ALU to speed up floating-point operations. Con-
        sider the case of floating-point addition and subtraction. In simplified terms, the
        pipeline could have four stages: (1) Compare the exponents; (2) Choose the exponent
        and align the significands; (3) Add or subtract significands; (4) Normalize the results.
        The pipeline can be considered to have two parallel threads, one handling exponents
        and one handling significands, and could start out like this:

                           Exponents                   Significands
                            a          b                A          B




                                  R                            R




        In this figure, the boxes labeled R refer to a set of registers used to hold temporary re-
        sults. Complete the block diagram that shows at a top level the structure of the pipeline.
```
