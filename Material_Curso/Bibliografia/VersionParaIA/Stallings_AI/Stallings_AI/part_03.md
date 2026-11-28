# The Central Processing Unit

Source: William Stallings, Computer Organization and Architecture, 8th edition (2010).


## PDF page 326

```text
       PART THREE
       The Central
       Processing Unit
P.1 ISSUES FOR PART THREE

   Up to this point, we have viewed the processor essentially as a “black box” and have
   considered its interaction with I/O and memory. Part Three examines the internal
   structure and function of the processor. The processor consists of registers, the arith-
   metic and logic unit, the instruction execution unit, a control unit, and the intercon-
   nections among these components. Architectural issues, such as instruction set
   design and data types, are covered. The part also looks at organizational issues, such
   as pipelining.


    ROAD MAP FOR PART THREE

          Chapter 9 Computer Arithmetic
          Chapter 9 examines the functionality of the arithmetic and logic unit
          (ALU) and focuses on the representation of numbers and techniques for
          implementing arithmetic operations. Processors typically support two
          types of arithmetic: integer, or fixed point, and floating point. For both
          cases, the chapter first examines the representation of numbers and then
          discusses arithmetic operations. The important IEEE 754 floating-point
          standard is examined in detail.

          Chapter 10 Instruction Sets: Characteristics and Functions
          From a programmer’s point of view, the best way to understand the oper-
          ation of a processor is to learn the machine instruction set that it executes.
          The complex topic of instruction set design occupies Chapters 10 and 11.
          Chapter 10 focuses on the functional aspects of instruction set design. The
          chapter examines the types of functions that are specified by computer in-
          structions and then looks specifically at the types of operands (which spec-
          ify the data to be operated on) and the types of operations (which specify
          the operations to be performed) commonly found in instruction sets. Then


                                                                                      303
```


## PDF page 327

```text
      the relationship of processor instructions to assembly language is briefly
      explained.

      Chapter 11 Instruction Sets: Addressing Modes
      and Formats
      Whereas Chapter 10 can be viewed as dealing with the semantics of in-
      struction sets, Chapter 11 is more concerned with the syntax of instruction
      sets. Specifically, Chapter 11 looks at the way in which memory addresses
      are specified and at the overall format of computer instructions.

      Chapter 12 Processor Structure and Function
      Chapter 12 is devoted to a discussion of the internal structure and func-
      tion of the processor. The chapter describes the use of registers as the
      CPU’s internal memory and then pulls together all of the material cov-
      ered so far to provide an overview of CPU structure and function. The
      overall organization (ALU, register file, control unit) is reviewed. Then
      the organization of the register file is discussed. The remainder of the
      chapter describes the functioning of the processor in executing machine
      instructions. The instruction cycle is examined to show the function and
      interrelationship of fetch, indirect, execute, and interrupt cycles. Finally,
      the use of pipelining to improve performance is explored in depth.

      Chapter 13 Reduced Instruction Set Computers
      The remainder of Part Three looks in more detail at the key trends in
      CPU design. Chapter 13 describes the approach associated with the con-
      cept of a reduced instruction set computer (RISC), which is one of the
      most significant innovations in computer organization and architecture in
      recent years. RISC architecture is a dramatic departure from the histori-
      cal trend in processor architecture. An analysis of this approach brings
      into focus many of the important issues in computer organization and ar-
      chitecture. The chapter examines the motivation for the use of RISC de-
      sign and then looks at the details of RISC instruction set design and RISC
      CPU architecture and compares RISC with the complex instruction set
      computer (CISC) approach.

      Chapter 14 Instruction-Level Parallelism and
      Superscalar Processors
      Chapter 14 examines an even more recent and equally important design in-
      novation: the superscalar processor. Although superscalar technology can
      be used on any processor, it is especially well suited to a RISC architecture.
      The chapter also looks at the general issue of instruction-level parallelism.




304
```
