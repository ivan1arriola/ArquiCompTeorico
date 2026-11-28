# Reduced Instruction Set Computers

Source: William Stallings, Computer Organization and Architecture, 8th edition (2010).


## PDF page 503

```text
                                            CHAPTER

REDUCED INSTRUCTION
SET COMPUTERS
      13.1  Instruction Execution Characteristics
                 Operations
                 Operands
                 Procedure Calls
                 Implications
      13.2 The Use of a Large Register File
                 Register Windows
                 Global Variables
                 Large Register File versus Cache
      13.3 Compiler-Based Register Optimization
      13.4 Reduced Instruction Set Architecture
                 Why CISC
                 Characteristics of Reduced Instruction Set Architectures
                 CISC versus RISC Characteristics
      13.5 Risc Pipelining
                 Pipelining with Regular Instructions
                 Optimization of Pipelining
      13.6 MIPS R4000
                 Instruction Set
                 Instruction Pipeline
      13.7 SPARC
                 SPARC Register Set
                 Instruction Set
                 Instruction Format
      13.8 RISC versus CISC Controversy
      13.9 Recommended Reading
      13.10 Key Terms, Review Questions, and Problems
480
```


## PDF page 504

```text
                                 REDUCED INSTRUCTION SET COMPUTERS                   481


                               KEY POINTS
 ◆ Studies of the execution behavior of high-level language programs have
   provided guidance in designing a new type of processor architecture: the
   reduced instruction set computer (RISC). Assignment statements predom-
   inate, suggesting that the simple movement of data should be optimized.
   There are also many IF and LOOP instructions, which suggest that the
   underlying sequence control mechanism needs to be optimized to permit
   efficient pipelining. Studies of operand reference patterns suggest that it
   should be possible to enhance performance by keeping a moderate number
   of operands in registers.
 ◆ These studies have motivated the key characteristics of RISC machines:
   (1) a limited instruction set with a fixed format, (2) a large number of regis-
   ters or the use of a compiler that optimizes register usage, and (3) an empha-
   sis on optimizing the instruction pipeline.
 ◆ The simple instruction set of a RISC lends itself to efficient pipelining
   because there are fewer and more predictable operations performed per
   instruction. A RISC instruction set architecture also lends itself to the
   delayed branch technique, in which branch instructions are rearranged with
   other instructions to improve pipeline efficiency.



Since the development of the stored-program computer around 1950, there have been
remarkably few true innovations in the areas of computer organization and architec-
ture. The following are some of the major advances since the birth of the computer:
   • The family concept: Introduced by IBM with its System/360 in 1964, followed
     shortly thereafter by DEC, with its PDP-8. The family concept decouples the
     architecture of a machine from its implementation. A set of computers is of-
     fered, with different price/performance characteristics, that presents the same
     architecture to the user. The differences in price and performance are due to
     different implementations of the same architecture.
   • Microprogrammed control unit: Suggested by Wilkes in 1951 and introduced
     by IBM on the S/360 line in 1964. Microprogramming eases the task of design-
     ing and implementing the control unit and provides support for the family
     concept.
   • Cache memory: First introduced commercially on IBM S/360 Model 85 in
     1968. The insertion of this element into the memory hierarchy dramatically
     improves performance.
   • Pipelining: A means of introducing parallelism into the essentially sequential
     nature of a machine-instruction program. Examples are instruction pipelining
     and vector processing.
   • Multiple processors: This category covers a number of different organizations
     and objectives.
```


## PDF page 505

```text
          • Reduced instruction set computer (RISC) architecture: This is the focus of this
            chapter.
             The RISC architecture is a dramatic departure from the historical trend in
       processor architecture. An analysis of the RISC architecture brings into focus many of
       the important issues in computer organization and architecture.
             Although RISC systems have been defined and designed in a variety of ways by
       different groups, the key elements shared by most designs are these:
          • A large number of general-purpose registers, and/or the use of compiler tech-
            nology to optimize register usage
          • A limited and simple instruction set
          • An emphasis on optimizing the instruction pipeline
       Table 13.1 compares several RISC and non-RISC systems.
             We begin this chapter with a brief survey of some results on instruction sets, and
       then examine each of the three topics just listed.This is followed by a description of two
       of the best-documented RISC designs.



 13.1 INSTRUCTION EXECUTION CHARACTERISTICS

       One of the most visible forms of evolution associated with computers is that of
       programming languages. As the cost of hardware has dropped, the relative cost of
       software has risen. Along with that, a chronic shortage of programmers has driven
       up software costs in absolute terms. Thus, the major cost in the life cycle of a system
       is software, not hardware. Adding to the cost, and to the inconvenience, is the ele-
       ment of unreliability: it is common for programs, both system and application, to
       continue to exhibit new bugs after years of operation.
             The response from researchers and industry has been to develop ever more
       powerful and complex high-level programming languages. These high-level lan-
       guages (HLLs) allow the programmer to express algorithms more concisely, take
       care of much of the detail, and often support naturally the use of structured pro-
       gramming or object-oriented design.
             Alas, this solution gave rise to another problem, known as the semantic gap,
       the difference between the operations provided in HLLs and those provided in
       computer architecture. Symptoms of this gap are alleged to include execution ineffi-
       ciency, excessive machine program size, and compiler complexity. Designers
       responded with architectures intended to close this gap. Key features include large
       instruction sets, dozens of addressing modes, and various HLL statements imple-
       mented in hardware. An example of the latter is the CASE machine instruction on
       the VAX. Such complex instruction sets are intended to
          • Ease the task of the compiler writer.
          • Improve execution efficiency, because complex sequences of operations can
            be implemented in microcode.
          • Provide support for even more complex and sophisticated HLLs.
```


## PDF page 506

```text
      Table 13.1 Characteristics of Some CISCs, RISCs, and Superscalar Processors

                                         Complex Instruction Set           Reduced Instruction
                                           (CISC) Computer                 Set (RISC) Computer             Superscalar

       Characteristic               IBM           VAX              Intel   SPARC        MIPS     PowerPC        Ultra    MIPS
                                   370/168        11/780           80486                R4000                  SPARC     R10000
       Year developed               1973           1978            1989      1987        1991     1993          1996      1996
       Number of instructions       208             303            235        69          94       225
       Instruction size (bytes)     2–6            2–57            1–11       4           4         4            4         4
       Addressing modes              4              22              11        1           1         2            1         1
       Number of general-            16             16              8       40–520        32       32          40–520      32
       purpose registers
       Control memory               420             480            246        —           —        —             —         —
       size (Kbits)
       Cache size (KBytes)           64             64              8         32         128      16–32          32        64
483
```


## PDF page 507

```text
             Meanwhile, a number of studies have been done over the years to determine
       the characteristics and patterns of execution of machine instructions generated
       from HLL programs. The results of these studies inspired some researchers to look
       for a different approach: namely, to make the architecture that supports the HLL
       simpler, rather than more complex.
             To understand the line of reasoning of the RISC advocates, we begin with a
       brief review of instruction execution characteristics. The aspects of computation of
       interest are as follows:
          • Operations performed: These determine the functions to be performed by the
            processor and its interaction with memory.
          • Operands used: The types of operands and the frequency of their use deter-
            mine the memory organization for storing them and the addressing modes for
            accessing them.
          • Execution sequencing: This determines the control and pipeline organization.
            In the remainder of this section, we summarize the results of a number of
       studies of high-level-language programs. All of the results are based on dynamic
       measurements. That is, measurements are collected by executing the program and
       counting the number of times some feature has appeared or a particular property
       has held true. In contrast, static measurements merely perform these counts on
       the source text of a program. They give no useful information on performance,
       because they are not weighted relative to the number of times each statement is
       executed.

       Operations
       A variety of studies have been made to analyze the behavior of HLL programs.
       Table 4.8, discussed in Chapter 4, includes key results from a number of studies.
       There is quite good agreement in the results of this mixture of languages and appli-
       cations. Assignment statements predominate, suggesting that the simple movement
       of data is of high importance. There is also a preponderance of conditional state-
       ments (IF, LOOP). These statements are implemented in machine language with
       some sort of compare and branch instruction. This suggests that the sequence con-
       trol mechanism of the instruction set is important.
             These results are instructive to the machine instruction set designer, indicating
       which types of statements occur most often and therefore should be supported in an
       “optimal” fashion. However, these results do not reveal which statements use the
       most time in the execution of a typical program. That is, given a compiled machine-
       language program, which statements in the source language cause the execution of
       the most machine-language instructions?
             To get at this underlying phenomenon, the Patterson programs [PATT82a],
       described in Appendix 4A, were compiled on the VAX, PDP-11, and Motorola
       68000 to determine the average number of machine instructions and memory ref-
       erences per statement type. The second and third columns in Table 13.2 show the
       relative frequency of occurrence of various HLL instructions in a variety of pro-
       grams; the data were obtained by observing the occurrences in running programs
       rather than just the number of times that statements occur in the source code.
```


## PDF page 508

```text
Table 13.2 Weighted Relative Dynamic Frequency of HLL Operations [PATT82a]

                                             Machine-Instruction       Memory-Reference
                 Dynamic Occurrence              Weighted                 Weighted

                 Pascal              C        Pascal           C        Pascal         C
 ASSIGN           45%               38%       13%          13%           14%         15%
 LOOP             5%                3%        42%          32%           33%         26%
 CALL             15%               12%       31%          33%           44%         45%
 IF               29%               43%       11%          21%           7%          13%
 GOTO              —                3%         —            —             —           —
 OTHER            6%                1%         3%           1%           2%           1%



        Hence these are dynamic frequency statistics. To obtain the data in columns four
        and five (machine-instruction weighted), each value in the second and third
        columns is multiplied by the number of machine instructions produced by the com-
        piler. These results are then normalized so that columns four and five show the rel-
        ative frequency of occurrence, weighted by the number of machine instructions per
        HLL statement. Similarly, the sixth and seventh columns are obtained by multiply-
        ing the frequency of occurrence of each statement type by the relative number of
        memory references caused by each statement. The data in columns four through
        seven provide surrogate measures of the actual time spent executing the various
        statement types. The results suggest that the procedure call/return is the most time-
        consuming operation in typical HLL programs.
               The reader should be clear on the significance of Table 13.2. This table indi-
        cates the relative significance of various statement types in an HLL, when that HLL
        is compiled for a typical contemporary instruction set architecture. Some other ar-
        chitecture could conceivably produce different results. However, this study pro-
        duces results that are representative for contemporary complex instruction set
        computer (CISC) architectures. Thus, they can provide guidance to those looking
        for more efficient ways to support HLLs.

        Operands
        Much less work has been done on the occurrence of types of operands, despite the
        importance of this topic. There are several aspects that are significant.
             The Patterson study already referenced [PATT82a] also looked at the dynamic
        frequency of occurrence of classes of variables (Table 13.3). The results, consistent
        between Pascal and C programs, show that the majority of references are to simple

                        Table 13.3 Dynamic Percentage of Operands

                                             Pascal        C         Average

                          Integer Constant    16%         23%          20%
                          Scalar Variable     58%         53%          55%
                          Array/Structure     26%         24%          25%
```


## PDF page 509

```text
       scalar variables. Further, more than 80% of the scalars were local (to the procedure)
       variables. In addition, references to arrays/structures require a previous reference to
       their index or pointer, which again is usually a local scalar. Thus, there is a prepon-
       derance of references to scalars, and these are highly localized.
              The Patterson study examined the dynamic behavior of HLL programs, inde-
       pendent of the underlying architecture. As discussed before, it is necessary to
       deal with actual architectures to examine program behavior more deeply. One
       study, [LUND77], examined DEC-10 instructions dynamically and found that each
       instruction on the average references 0.5 operand in memory and 1.4 registers. Sim-
       ilar results are reported in [HUCK83] for C, Pascal, and FORTRAN programs on
       S/370, PDP-11, and VAX. Of course, these figures depend highly on both the architec-
       ture and the compiler, but they do illustrate the frequency of operand accessing.
              These latter studies suggest the importance of an architecture that lends itself
       to fast operand accessing, because this operation is performed so frequently. The
       Patterson study suggests that a prime candidate for optimization is the mechanism
       for storing and accessing local scalar variables.


       Procedure Calls
       We have seen that procedure calls and returns are an important aspect of HLL pro-
       grams. The evidence (Table 13.2) suggests that these are the most time-consuming
       operations in compiled HLL programs. Thus, it will be profitable to consider ways of
       implementing these operations efficiently. Two aspects are significant: the number
       of parameters and variables that a procedure deals with, and the depth of nesting.
             Tanenbaum’s study [TANE78] found that 98% of dynamically called proce-
       dures were passed fewer than six arguments and that 92% of them used fewer than
       six local scalar variables. Similar results were reported by the Berkeley RISC team
       [KATE83], as shown in Table 13.4. These results show that the number of words re-
       quired per procedure activation is not large. The studies reported earlier indicated
       that a high proportion of operand references is to local scalar variables. These stud-
       ies show that those references are in fact confined to relatively few variables.
             The same Berkeley group also looked at the pattern of procedure calls and
       returns in HLL programs. They found that it is rare to have a long uninterrupted
       sequence of procedure calls followed by the corresponding sequence of returns.


         Table 13.4 Procedure Arguments and Local Scalar Variables

           Percentage of Executed          Compiler, Interpreter,       Small Nonnumeric
            Procedure Calls With             and Typesetter                Programs

            3 arguments                             0–7%                      0–5%
            5 arguments                             0–3%                        0%
            8 words of arguments and               1–20%                      0–6%
          local scalars
            12 words of arguments and               1–6%                      0–3%
          local scalars
```


## PDF page 510

```text
   Rather, they found that a program remains confined to a rather narrow window of
   procedure-invocation depth. This is illustrated in Figure 4.21, which was discussed in
   Chapter 4. These results reinforce the conclusion that operand references are highly
   localized.

   Implications
   A number of groups have looked at results such as those just reported and have
   concluded that the attempt to make the instruction set architecture close to HLLs
   is not the most effective design strategy. Rather, the HLLs can best be supported
   by optimizing performance of the most time-consuming features of typical HLL
   programs.
         Generalizing from the work of a number of researchers, three elements emerge
   that, by and large, characterize RISC architectures. First, use a large number of reg-
   isters or use a compiler to optimize register usage. This is intended to optimize
   operand referencing. The studies just discussed show that there are several refer-
   ences per HLL instruction and that there is a high proportion of move (assignment)
   statements. This, coupled with the locality and predominance of scalar references,
   suggests that performance can be improved by reducing memory references at the
   expense of more register references. Because of the locality of these references, an
   expanded register set seems practical.
         Second, careful attention needs to be paid to the design of instruction pipelines.
   Because of the high proportion of conditional branch and procedure call instruc-
   tions, a straightforward instruction pipeline will be inefficient. This manifests itself
   as a high proportion of instructions that are prefetched but never executed.
         Finally, a simplified (reduced) instruction set is indicated. This point is not as
   obvious as the others, but should become clearer in the ensuing discussion.



13.2 THE USE OF A LARGE REGISTER FILE

   The results summarized in Section 13.1 point out the desirability of quick access to
   operands. We have seen that there is a large proportion of assignment statements in
   HLL programs, and many of these are of the simple form A ; B. Also, there is a
   significant number of operand accesses per HLL statement. If we couple these re-
   sults with the fact that most accesses are to local scalars, heavy reliance on register
   storage is suggested.
          The reason that register storage is indicated is that it is the fastest available
   storage device, faster than both main memory and cache. The register file is physi-
   cally small, on the same chip as the ALU and control unit, and employs much shorter
   addresses than addresses for cache and memory. Thus, a strategy is needed that will
   allow the most frequently accessed operands to be kept in registers and to minimize
   register-memory operations.
          Two basic approaches are possible, one based on software and the other on
   hardware. The software approach is to rely on the compiler to maximize register
   usage. The compiler will attempt to allocate registers to those variables that will be
```


## PDF page 511

```text
       used the most in a given time period. This approach requires the use of sophisticated
       program-analysis algorithms. The hardware approach is simply to use more registers
       so that more variables can be held in registers for longer periods of time.
             In this section, we will discuss the hardware approach. This approach has been
       pioneered by the Berkeley RISC group [PATT82a]; was used in the first commercial
       RISC product, the Pyramid [RAGA83]; and is currently used in the popular SPARC
       architecture.

       Register Windows
       On the face of it, the use of a large set of registers should decrease the need to access
       memory. The design task is to organize the registers in such a fashion that this goal is
       realized.
              Because most operand references are to local scalars, the obvious approach is
       to store these in registers, with perhaps a few registers reserved for global variables.
       The problem is that the definition of local changes with each procedure call and re-
       turn, operations that occur frequently. On every call, local variables must be saved
       from the registers into memory, so that the registers can be reused by the called
       program. Furthermore, parameters must be passed. On return, the variables of the
       parent program must be restored (loaded back into registers) and results must be
       passed back to the parent program.
              The solution is based on two other results reported in Section 13.1. First, a typ-
       ical procedure employs only a few passed parameters and local variables (Table
       13.4). Second, the depth of procedure activation fluctuates within a relatively nar-
       row range (Figure 4.21). To exploit these properties, multiple small sets of registers
       are used, each assigned to a different procedure. A procedure call automatically
       switches the processor to use a different fixed-size window of registers, rather than
       saving registers in memory. Windows for adjacent procedures are overlapped to
       allow parameter passing.
              The concept is illustrated in Figure 13.1. At any time, only one window of regis-
       ters is visible and is addressable as if it were the only set of registers (e.g., addresses 0
       through N - 1). The window is divided into three fixed-size areas. Parameter registers
       hold parameters passed down from the procedure that called the current procedure
       and hold results to be passed back up. Local registers are used for local variables, as as-
       signed by the compiler. Temporary registers are used to exchange parameters and re-
       sults with the next lower level (procedure called by current procedure).The temporary
       registers at one level are physically the same as the parameter registers at the next


                 Parameter     Local      Temporary
                                                        Level J
                  registers   registers    registers


                                          Call/return


                                          Parameter      Local      Temporary
                                           registers    registers    registers   Level J  1

               Figure 13.1 Overlapping Register Windows
```


## PDF page 512

```text
lower level.This overlap permits parameters to be passed without the actual movement
of data. Keep in mind that, except for the overlap, the registers at two different levels
are physically distinct. That is, the parameter and local registers at level J are disjoint
from the local and temporary registers at level J + 1.
      To handle any possible pattern of calls and returns, the number of register win-
dows would have to be unbounded. Instead, the register windows can be used to hold
the few most recent procedure activations. Older activations must be saved in memory
and later restored when the nesting depth decreases. Thus, the actual organization of
the register file is as a circular buffer of overlapping windows. Two notable examples
of this approach are Sun’s SPARC architecture, described in Section 13.7, and the
IA-64 architecture used in Intel’s Itanium processor, described in Chapter 21.
      The circular organization is shown in Figure 13.2, which depicts a circular
buffer of six windows. The buffer is filled to a depth of 4 (A called B; B called C; C
called D) with procedure D active. The current-window pointer (CWP) points to the
window of the currently active procedure. Register references by a machine instruc-
tion are offset by this pointer to determine the actual physical register. The saved-
window pointer (SWP) identifies the window most recently saved in memory. If
procedure D now calls procedure E, arguments for E are placed in D’s temporary
registers (the overlap between w3 and w4) and the CWP is advanced by one window.


             Restore                                    A.temp =
                        Save
                                                        B.param

                                                                    B.loc
                                           A.loc

                                 A.param                                      B.temp =
                                                                              C.param
                       Saved
                       window                       w0        w1
                       pointer
                                                   w5              w2            C.loc
                                 (F)
                                                        w4    w3
                                                                              C.temp =
                                                                              D.param


                                            (E)                    D.loc



                                                                    Current
                                                                    window
                                                                    pointer


                                                                    Call


                                                                    Return

        Figure 13.2     Circular-Buffer Organization of Overlapped Windows
```


## PDF page 513

```text
              If procedure E then makes a call to procedure F, the call cannot be made with
       the current status of the buffer. This is because F’s window overlaps A’s window. If F
       begins to load its temporary registers, preparatory to a call, it will overwrite the pa-
       rameter registers of A (A.in). Thus, when CWP is incremented (modulo 6) so that it
       becomes equal to SWP, an interrupt occurs, and A’s window is saved. Only the first
       two portions (A.in and A.loc) need be saved. Then, the SWP is incremented and the
       call to F proceeds. A similar interrupt can occur on returns. For example, subsequent
       to the activation of F, when B returns to A, CWP is decremented and becomes equal
       to SWP. This causes an interrupt that results in the restoration of A’s window.
              From the preceding, it can be seen that an N-window register file can hold
       only N - 1 procedure activations. The value of N need not be large. As was men-
       tioned in Appendix 4A, one study [TAMI83] found that, with 8 windows, a save or
       restore is needed on only 1% of the calls or returns. The Berkeley RISC computers
       use 8 windows of 16 registers each. The Pyramid computer employs 16 windows of
       32 registers each.

       Global Variables
       The window scheme just described provides an efficient organization for storing
       local scalar variables in registers. However, this scheme does not address the need to
       store global variables, those accessed by more than one procedure. Two options sug-
       gest themselves. First, variables declared as global in an HLL can be assigned mem-
       ory locations by the compiler, and all machine instructions that reference these
       variables will use memory-reference operands. This is straightforward, from both
       the hardware and software (compiler) points of view. However, for frequently ac-
       cessed global variables, this scheme is inefficient.
             An alternative is to incorporate a set of global registers in the processor. These
       registers would be fixed in number and available to all procedures. A unified num-
       bering scheme can be used to simplify the instruction format. For example, refer-
       ences to registers 0 through 7 could refer to unique global registers, and references
       to registers 8 through 31 could be offset to refer to physical registers in the current
       window. There is an increased hardware burden to accommodate the split in register
       addressing. In addition, the compiler must decide which global variables should be
       assigned to registers.

       Large Register File versus Cache
       The register file, organized into windows, acts as a small, fast buffer for holding a
       subset of all variables that are likely to be used the most heavily. From this point of
       view, the register file acts much like a cache memory, although a much faster memory.
       The question therefore arises as to whether it would be simpler and better to use a
       cache and a small traditional register file.
             Table 13.5 compares characteristics of the two approaches. The window-based
       register file holds all the local scalar variables (except in the rare case of window over-
       flow) of the most recent N - 1 procedure activations. The cache holds a selection of
       recently used scalar variables. The register file should save time, because all local
       scalar variables are retained. On the other hand, the cache may make more efficient
       use of space, because it is reacting to the situation dynamically. Furthermore, caches
```


## PDF page 514

```text
       Table 13.5 Characteristics of Large-Register-File and Cache Organizations

               Large Register File                           Cache

        All local scalars                         Recently-used local scalars
        Individual variables                      Blocks of memory
        Compiler-assigned global variables        Recently-used global variables
        Save/Restore based on procedure           Save/Restore based on cache
        nesting depth                             replacement algorithm
        Register addressing                       Memory addressing




generally treat all memory references alike, including instructions and other types of
data.Thus, savings in these other areas are possible with a cache and not a register file.
       A register file may make inefficient use of space, because not all procedures
will need the full window space allotted to them. On the other hand, the cache suf-
fers from another sort of inefficiency: Data are read into the cache in blocks. Whereas
the register file contains only those variables in use, the cache reads in a block of
data, some or much of which will not be used.
       The cache is capable of handling global as well as local variables. There are
usually many global scalars, but only a few of them are heavily used [KATE83]. A
cache will dynamically discover these variables and hold them. If the window-based
register file is supplemented with global registers, it too can hold some global
scalars. However, it is difficult for a compiler to determine which globals will be
heavily used.
       With the register file, the movement of data between registers and memory is
determined by the procedure nesting depth. Because this depth usually fluctuates
within a narrow range, the use of memory is relatively infrequent. Most cache mem-
ories are set associative with a small set size. Thus, there is the danger that other data
or instructions will overwrite frequently used variables.
       Based on the discussion so far, the choice between a large window-based reg-
ister file and a cache is not clear-cut. There is one characteristic, however, in which
the register approach is clearly superior and which suggests that a cache-based sys-
tem will be noticeably slower. This distinction shows up in the amount of addressing
overhead experienced by the two approaches.
       Figure 13.3 illustrates the difference. To reference a local scalar in a window-
based register file, a “virtual” register number and a window number are used. These
can pass through a relatively simple decoder to select one of the physical registers.
To reference a memory location in cache, a full-width memory address must be gen-
erated. The complexity of this operation depends on the addressing mode. In a set
associative cache, a portion of the address is used to read a number of words and
tags equal to the set size. Another portion of the address is compared with the tags,
and one of the words that were read is selected. It should be clear that even if the
cache is as fast as the register file, the access time will be considerably longer. Thus,
from the point of view of performance, the window-based register file is superior for
local scalars. Further performance improvement could be achieved by the addition
of a cache for instructions only.
```


## PDF page 515

```text
                            Instruction
                                          R
                                                                Registers

                                                                              Data
                         W#               Decoder



                                          (a) Windows-based register file


                            Instruction
                                   A




                                                      Tags      Data




                                       Compare                  Select

                                                                            Data
                                                    (b) Cache
                         Figure 13.3 Referencing a Scalar



 13.3 COMPILER-BASED REGISTER OPTIMIZATION

       Let us assume now that only a small number (e.g., 16–32) of registers is available on
       the target RISC machine. In this case, optimized register usage is the responsibility
       of the compiler. A program written in a high-level language has, of course, no ex-
       plicit references to registers. Rather, program quantities are referred to symbolically.
       The objective of the compiler is to keep the operands for as many computations as
       possible in registers rather than main memory, and to minimize load-and-store
       operations.
              In general, the approach taken is as follows. Each program quantity that is a
       candidate for residing in a register is assigned to a symbolic or virtual register. The
       compiler then maps the unlimited number of symbolic registers into a fixed number
       of real registers. Symbolic registers whose usage does not overlap can share the
       same real register. If, in a particular portion of the program, there are more quanti-
       ties to deal with than real registers, then some of the quantities are assigned to mem-
       ory locations. Load-and-store instructions are used to position quantities in registers
       temporarily for computational operations.
```


## PDF page 516

```text
                   The essence of the optimization task is to decide which quantities are to be as-
            signed to registers at any given point in the program. The technique most commonly
            used in RISC compilers is known as graph coloring, which is a technique borrowed
            from the discipline of topology [CHAI82, CHOW86, COUT86, CHOW90].
                   The graph coloring problem is this. Given a graph consisting of nodes and
            edges, assign colors to nodes such that adjacent nodes have different colors, and do
            this in such a way as to minimize the number of different colors. This problem is
            adapted to the compiler problem in the following way. First, the program is analyzed
            to build a register interference graph. The nodes of the graph are the symbolic regis-
            ters. If two symbolic registers are “live” during the same program fragment, then they
            are joined by an edge to depict interference. An attempt is then made to color the
            graph with n colors, where n is the number of registers. Nodes that share the same
            color can be assigned to the same register. If this process does not fully succeed, then
            those nodes that cannot be colored must be placed in memory, and loads and stores
            must be used to make space for the affected quantities when they are needed.
                   Figure 13.4 is a simple example of the process. Assume a program with six
            symbolic registers to be compiled into three actual registers. Figure 13.4a shows the
            time sequence of active use of each symbolic register. The dashed horizontal lines
            indicate successive instruction executions. Figure 13.4b shows the register interfer-
            ence graph (shading and cross-hatching are used instead of colors). A possible col-
            oring with three colors is indicated. Because symbolic registers A and D do not
            interfere, the compile can assign both of these to physical register R1. Similarly, sym-
            bolic registers C and E can be assigned to register R3. One symbolic register, F, is
            left uncolored and must be dealt with using loads and stores.
                   In general, there is a trade-off between the use of a large set of registers and
            compiler-based register optimization. For example, [BRAD91a] reports on a study
            that modeled a RISC architecture with features similar to the Motorola 88000 and
            the MIPS R2000. The researchers varied the number of registers from 16 to 128, and

                     Symbolic registers
       A        B        C       D        E        F
                                                                        B
                                                           A
Time




        D
                           E

                                                                        D                            F
                                                           C                             E

       R1       R2      R3
        Actual registers

        (a) Time sequence of active use of registers               (b) Register interference graph
Figure 13.4 Graph Coloring Approach
```


## PDF page 517

```text
       they considered both the use of all general-purpose registers and registers split
       between integer and floating-point use. Their study showed that with even simple
       register optimization, there is little benefit to the use of more than 64 registers. With
       reasonably sophisticated register optimization techniques, there is only marginal
       performance improvement with more than 32 registers. Finally, they noted that with
       a small number of registers (e.g., 16), a machine with a shared register organization
       executes faster than one with a split organization. Similar conclusions can be drawn
       from [HUGU91], which reports on a study that is primarily concerned with optimiz-
       ing the use of a small number of registers rather than comparing the use of large
       register sets with optimization efforts.

 13.4 REDUCED INSTRUCTION SET ARCHITECTURE

       In this section, we look at some of the general characteristics of and the motivation
       for a reduced instruction set architecture. Specific examples will be seen later in this
       chapter. We begin with a discussion of motivations for contemporary complex in-
       struction set architectures.

       Why CISC
       We have noted the trend to richer instruction sets, which include a larger number of
       instructions and more complex instructions. Two principal reasons have motivated
       this trend: a desire to simplify compilers and a desire to improve performance.
       Underlying both of these reasons was the shift to HLLs on the part of programmers;
       architects attempted to design machines that provided better support for HLLs.
             It is not the intent of this chapter to say that the CISC designers took the
       wrong direction. Indeed, because technology continues to evolve and because archi-
       tectures exist along a spectrum rather than in two neat categories, a black-and-white
       assessment is unlikely ever to emerge. Thus, the comments that follow are simply
       meant to point out some of the potential pitfalls in the CISC approach and to pro-
       vide some understanding of the motivation of the RISC adherents.
             The first of the reasons cited, compiler simplification, seems obvious. The task of
       the compiler writer is to generate a sequence of machine instructions for each HLL
       statement. If there are machine instructions that resemble HLL statements, this task is
       simplified. This reasoning has been disputed by the RISC researchers ([HENN82],
       [RADI83], [PATT82b]).They have found that complex machine instructions are often
       hard to exploit because the compiler must find those cases that exactly fit the con-
       struct. The task of optimizing the generated code to minimize code size, reduce in-
       struction execution count, and enhance pipelining is much more difficult with a
       complex instruction set. As evidence of this, studies cited earlier in this chapter indi-
       cate that most of the instructions in a compiled program are the relatively simple ones.
             The other major reason cited is the expectation that a CISC will yield smaller,
       faster programs. Let us examine both aspects of this assertion: that programs will be
       smaller and that they will execute faster.
             There are two advantages to smaller programs. First, because the program
       takes up less memory, there is a savings in that resource. With memory today being
       so inexpensive, this potential advantage is no longer compelling. More important,
```


## PDF page 518

```text
    Table 13.6 Code Size Relative to RISC I

                          [PATT82a]                [KATE83]              [HEAT84]
                         11 C Programs           12 C Programs          5 C Programs

     RISC I                    1.0                    1.0                    1.0
     VAX-11/780                0.8                    0.67
     M68000                    0.9                                           0.9
     Z8002                     1.2                                           1.12
     PDP-11/70                 0.9                    0.71



smaller programs should improve performance, and this will happen in two ways.
First, fewer instructions means fewer instruction bytes to be fetched. Second, in a
paging environment, smaller programs occupy fewer pages, reducing page faults.
       The problem with this line of reasoning is that it is far from certain that a CISC
program will be smaller than a corresponding RISC program. In many cases, the CISC
program, expressed in symbolic machine language, may be shorter (i.e., fewer instruc-
tions), but the number of bits of memory occupied may not be noticeably smaller. Table
13.6 shows results from three studies that compared the size of compiled C programs
on a variety of machines, including RISC I, which has a reduced instruction set archi-
tecture. Note that there is little or no savings using a CISC over a RISC. It is also inter-
esting to note that the VAX, which has a much more complex instruction set than the
PDP-11, achieves very little savings over the latter. These results were confirmed by
IBM researchers [RADI83], who found that the IBM 801 (a RISC) produced code that
was 0.9 times the size of code on an IBM S/370. The study used a set of PL/I programs.
       There are several reasons for these rather surprising results. We have already
noted that compilers on CISCs tend to favor simpler instructions, so that the concise-
ness of the complex instructions seldom comes into play. Also, because there are
more instructions on a CISC, longer opcodes are required, producing longer instruc-
tions. Finally, RISCs tend to emphasize register rather than memory references, and
the former require fewer bits. An example of this last effect is discussed presently.
       So the expectation that a CISC will produce smaller programs, with the atten-
dant advantages, may not be realized. The second motivating factor for increasingly
complex instruction sets was that instruction execution would be faster. It seems to
make sense that a complex HLL operation will execute more quickly as a single
machine instruction rather than as a series of more primitive instructions. However,
because of the bias toward the use of those simpler instructions, this may not be so.
The entire control unit must be made more complex, and/or the microprogram
control store must be made larger, to accommodate a richer instruction set. Either
factor increases the execution time of the simple instructions.
       In fact, some researchers have found that the speedup in the execution of com-
plex functions is due not so much to the power of the complex machine instructions
as to their residence in high-speed control store [RADI83]. In effect, the control
store acts as an instruction cache. Thus, the hardware architect is in the position of
trying to determine which subroutines or functions will be used most frequently and
assigning those to the control store by implementing them in microcode. The results
have been less than encouraging. On S/390 systems, instructions such as Translate
```


## PDF page 519

```text
       and Extended-Precision-Floating-Point-Divide reside in high-speed storage, while
       the sequence involved in setting up procedure calls or initiating an interrupt handler
       are in slower main memory.
             Thus, it is far from clear that a trend to increasingly complex instruction sets is
       appropriate. This has led a number of groups to pursue the opposite path.

       Characteristics of Reduced Instruction Set Architectures
       Although a variety of different approaches to reduced instruction set architecture
       have been taken, certain characteristics are common to all of them:
          • One instruction per cycle
          • Register-to-register operations
          • Simple addressing modes
          • Simple instruction formats
       Here, we provide a brief discussion of these characteristics. Specific examples are
       explored later in this chapter.
              The first characteristic listed is that there is one machine instruction per ma-
       chine cycle. A machine cycle is defined to be the time it takes to fetch two operands
       from registers, perform an ALU operation, and store the result in a register. Thus,
       RISC machine instructions should be no more complicated than, and execute about
       as fast as, microinstructions on CISC machines (discussed in Part Four). With
       simple, one-cycle instructions, there is little or no need for microcode; the machine
       instructions can be hardwired. Such instructions should execute faster than compa-
       rable machine instructions on other machines, because it is not necessary to access a
       microprogram control store during instruction execution.
              A second characteristic is that most operations should be register to register,
       with only simple LOAD and STORE operations accessing memory. This design fea-
       ture simplifies the instruction set and therefore the control unit. For example, a
       RISC instruction set may include only one or two ADD instructions (e.g., integer
       add, add with carry); the VAX has 25 different ADD instructions. Another benefit is
       that such an architecture encourages the optimization of register use, so that fre-
       quently accessed operands remain in high-speed storage.
              This emphasis on register-to-register operations is notable for RISC designs.
       Contemporary CISC machines provide such instructions but also include memory-
       to-memory and mixed register/memory operations. Attempts to compare these ap-
       proaches were made in the 1970s, before the appearance of RISCs. Figure 13.5a
       illustrates the approach taken. Hypothetical architectures were evaluated on pro-
       gram size and the number of bits of memory traffic. Results such as this one led one
       researcher to suggest that future architectures should contain no registers at all
       [MYER78]. One wonders what he would have thought, at the time, of the RISC ma-
       chine once produced by Pyramid, which contained no less than 528 registers!
              What was missing from those studies was a recognition of the frequent access
       to a small number of local scalars and that, with a large bank of registers or an opti-
       mizing compiler, most operands could be kept in registers for long periods of time.
       Thus, Figure 13.5b may be a fairer comparison.
              A third characteristic is the use of simple addressing modes. Almost all RISC
       instructions use simple register addressing. Several additional modes, such as dis-
```


## PDF page 520

```text
   8              16                   16                  16               8     4         16
  Add              B                   C                   A            Load      RB           B
                                                                        Load      RC           B
                           Memory to memory
                        I  56, D  96, M  152                         Add      R RB RC
                                                                                 A
                                                                        Store    R            A
                                                                                 A
                                                                              Register to memory
                                                                          I  104, D  96, M  200
                                                   (a) A   BC

   8              16                   16                  16                8     4   4   4
  Add              B                   C                   A                Add   RA RB RC
  Add              A                   C                   B                Add   RB RA RC
  Sub              B                   D                   D                Sub   RD RD RB

                           Memory to memory                               Register to memory
                       I  168, D  288, M  456                        I  60, D  0, M  60
                                       (b) A   B  C; B    A  C; D   DB

 I  number of bytes occupied by executed instructions
 D  number of bytes occupied by data
 M  total memory traffic  I  D
Figure 13.5 Two Comparisons of Register-to-Register and Memory-to-Memory Approaches


        placement and PC-relative, may be included. Other, more complex modes can be
        synthesized in software from the simple ones. Again, this design feature simplifies
        the instruction set and the control unit.
               A final common characteristic is the use of simple instruction formats. Gener-
        ally, only one or a few formats are used. Instruction length is fixed and aligned on
        word boundaries. Field locations, especially the opcode, are fixed. This design
        feature has a number of benefits. With fixed fields, opcode decoding and register
        operand accessing can occur simultaneously. Simplified formats simplify the control
        unit. Instruction fetching is optimized because word-length units are fetched. Align-
        ment on a word boundary also means that a single instruction does not cross page
        boundaries.
               Taken together, these characteristics can be assessed to determine the poten-
        tial performance benefits of the RISC approach. A certain amount of “circumstan-
        tial evidence” can be presented. First, more effective optimizing compilers can be
        developed. With more-primitive instructions, there are more opportunities for mov-
        ing functions out of loops, reorganizing code for efficiency, maximizing register uti-
        lization, and so forth. It is even possible to compute parts of complex instructions at
        compile time. For example, the S/390 Move Characters (MVC) instruction moves a
        string of characters from one location to another. Each time it is executed, the move
        will depend on the length of the string, whether and in which direction the locations
        overlap, and what the alignment characteristics are. In most cases, these will all be
        known at compile time. Thus, the compiler could produce an optimized sequence of
        primitive instructions for this function.
               A second point, already noted, is that most instructions generated by a compiler
        are relatively simple anyway. It would seem reasonable that a control unit built
```


## PDF page 521

```text
       specifically for those instructions and using little or no microcode could execute
       them faster than a comparable CISC.
             A third point relates to the use of instruction pipelining. RISC researchers feel
       that the instruction pipelining technique can be applied much more effectively with
       a reduced instruction set. We examine this point in some detail presently.
             A final, and somewhat less significant, point is that RISC processors are more
       responsive to interrupts because interrupts are checked between rather elementary
       operations. Architectures with complex instructions either restrict interrupts to in-
       struction boundaries or must define specific interruptible points and implement
       mechanisms for restarting an instruction.
             The case for improved performance for a reduced instruction set architecture is
       strong, but one could perhaps still make an argument for CISC. A number of studies
       have been done but not on machines of comparable technology and power. Further,
       most studies have not attempted to separate the effects of a reduced instruction set and
       the effects of a large register file. The “circumstantial evidence,” however, is suggestive.

       CISC versus RISC Characteristics
       After the initial enthusiasm for RISC machines, there has been a growing realiza-
       tion that (1) RISC designs may benefit from the inclusion of some CISC features
       and that (2) CISC designs may benefit from the inclusion of some RISC features.
       The result is that the more recent RISC designs, notably the PowerPC, are no longer
       “pure” RISC and the more recent CISC designs, notably the Pentium II and later
       Pentium models, do incorporate some RISC characteristics.
             An interesting comparison in [MASH95] provides some insight into this issue.
       Table 13.7 lists a number of processors and compares them across a number of char-
       acteristics. For purposes of this comparison, the following are considered typical of a
       classic RISC:
         1. A single instruction size.
         2. That size is typically 4 bytes.
         3. A small number of data addressing modes, typically less than five.This parameter
            is difficult to pin down. In the table, register and literal modes are not counted
            and different formats with different offset sizes are counted separately.
         4. No indirect addressing that requires you to make one memory access to get the
            address of another operand in memory.
         5. No operations that combine load/store with arithmetic (e.g., add from memory,
            add to memory).
         6. No more than one memory-addressed operand per instruction.
         7. Does not support arbitrary alignment of data for load/store operations.
         8. Maximum number of uses of the memory management unit (MMU) for a data
            address in an instruction.
         9. Number of bits for integer register specifier equal to five or more. This means
            that at least 32 integer registers can be explicitly referenced at a time.
        10. Number of bits for floating-point register specifier equal to four or more.This means
            that at least 16 floating-point registers can be explicitly referenced at a time.
```


## PDF page 522

```text
      Table 13.7 Characteristics of Some Processors

                                                                                                                               Number of
                         Number            Max                                  Load/store     Max                      Max      bits for   Number of
                             of        instruction    Number of                 combined     number of   Unaligned    Number     integer    bits for FP
                        instruction        size       addressing    Indirect       with       memory     addressing   of MMU     register     register
       Processor           sizes         in bytes       modes      addressing   arithmetic   operands     allowed       uses    specifier    specifier

       AMD29000              1               4               1        no           no            1          no          1          8            3a
       MIPS R2000            1               4               1        no           no            1          no          1          5            4
       SPARC                 1               4               2        no           no            1          no          1          5            4
       MC88000               1               4               3        no           no            1          no          1          5            4
       HP PA                 1               4               10a      no           no            1          no          1          5            4
       IBM RT/PC             2a              4               1        no           no            1          no          1          4a           3a
       IBM RS/6000           1               4               4        no           no            1          yes         1          5            5
       Intel i860            1               4               4        no           no            1          no          1          5            4
       IBM 3090              4               8               2b       nob          yes           2          yes         4          4            2
       Intel 80486           12             12               15       nob          yes           2          yes         4          3            3
       NSC 32016             21             21               23       yes          yes           2          yes         4          3            3
       MC68040               11             22               44       yes          yes           2          yes         8          4            3
       VAX                   56             56               22       yes          yes           6          yes         24         4            0
       Clipper               4a             8a               9a       no           no            1           0          2          4a           3a
       Intel 80960           2a             8a               9a       no           no            1          yesa        —          5            3a

       a
        RISC that does not conform to this characteristic.
       b
        CISC that does not conform to this characteristic.
499
```


## PDF page 523

```text
             Items 1 through 3 are an indication of instruction decode complexity. Items 4
       through 8 suggest the ease or difficulty of pipelining, especially in the presence of
       virtual memory requirements. Items 9 and 10 are related to the ability to take good
       advantage of compilers.
             In the table, the first eight processors are clearly RISC architectures, the next
       five are clearly CISC, and the last two are processors often thought of as RISC that
       in fact have many CISC characteristics.



 13.5 RISC PIPELINING

       Pipelining with Regular Instructions
       As we discussed in Section 12.4, instruction pipelining is often used to enhance per-
       formance. Let us reconsider this in the context of a RISC architecture. Most instruc-
       tions are register to register, and an instruction cycle has the following two stages:
          • I: Instruction fetch.
          • E: Execute. Performs an ALU operation with register input and output.
       For load and store operations, three stages are required:
          • I: Instruction fetch.
          • E: Execute. Calculates memory address
          • D: Memory. Register-to-memory or memory-to-register operation.
              Figure 13.6a depicts the timing of a sequence of instructions using no pipelin-
       ing. Clearly, this is a wasteful process. Even very simple pipelining can substantially
       improve performance. Figure 13.6b shows a two-stage pipelining scheme, in which
       the I and E stages of two different instructions are performed simultaneously. The
       two stages of the pipeline are an instruction fetch stage, and an execute/memory
       stage that executes the instruction, including register-to-memory and memory-
       to-register operations. Thus we see that the instruction fetch stage of the second
       instruction can e performed in parallel with the first part of the execute/memory
       stage. However, the execute/memory stage of the second instruction must be delayed
       until the first instruction clears the second stage of the pipeline.This scheme can yield
       up to twice the execution rate of a serial scheme. Two problems prevent the maxi-
       mum speedup from being achieved. First, we assume that a single-port memory is
       used and that only one memory access is possible per stage. This requires the inser-
       tion of a wait state in some instructions. Second, a branch instruction interrupts the
       sequential flow of execution. To accommodate this with minimum circuitry, a NOOP
       instruction can be inserted into the instruction stream by the compiler or assembler.
              Pipelining can be improved further by permitting two memory accesses per
       stage. This yields the sequence shown in Figure 13.6c. Now, up to three instructions
       can be overlapped, and the improvement is as much as a factor of 3. Again, branch
       instructions cause the speedup to fall short of the maximum possible. Also, note that
       data dependencies have an effect. If an instruction needs an operand that is altered
```


## PDF page 524

```text
Load rA       M      I E D                        Load rA       M      I E D
Load rB       M            I E D                  Load rB       M        I   E D
Add rC       rA  rB             I E              Add    rC    rA  rB       I   E
Store M      rC                      I E D        Store M       rC               I E D
Branch X                                      I E Branch X                         I   E
                                                  NOOP                                 I E
              (a) Sequential execution                   (b) Two-stage pipelined timing


Load rA         M      I E D                       Load rA      M         I E1 E2 D
Load rB         M        I E D                     Load rB      M           I E1 E2 D
NOOP                       I E                     NOOP                        I E1 E2
Add    rC      rA  rB       I E                   NOOP                           I E1 E2
Store M        rC              I E D               Add    rC   rA  rB              I E1 E2
Branch X                         I E               Store M     rC                      I E1 E2 D
NOOP                               I E             Branch X                               I E1 E2
                                                   NOOP                                     I E1 E2
                                                   NOOP                                        I E1 E2
           (c) Three-stage pipelined timing              (d) Four-stage pipelined timing
Figure 13.6 The Effects of Pipelining


       by the preceding instruction, a delay is required. Again, this can be accomplished by
       a NOOP.
            The pipelining discussed so far works best if the three stages are of approxi-
       mately equal duration. Because the E stage usually involves an ALU operation, it
       may be longer. In this case, we can divide into two substages:
              • E1: Register file read
              • E2: ALU operation and register write
             Because of the simplicity and regularity of a RISC instruction set, the design
       of the phasing into three or four stages is easily accomplished. Figure 13.6d shows
       the result with a four-stage pipeline. Up to four instructions at a time can be under
       way, and the maximum potential speedup is a factor of 4. Note again the use of
       NOOPs to account for data and branch delays.

       Optimization of Pipelining
       Because of the simple and regular nature of RISC instructions, pipelining schemes
       can be efficiently employed. There are few variations in instruction execution dura-
       tion, and the pipeline can be tailored to reflect this. However, we have seen that data
       and branch dependencies reduce the overall execution rate.
       DELAYED BRANCH To compensate for these dependencies, code reorganization tech-
       niques have been developed. First, let us consider branching instructions. Delayed
       branch, a way of increasing the efficiency of the pipeline, makes use of a branch that
       does not take effect until after execution of the following instruction (hence the term
       delayed). The instruction location immediately following the branch is referred to as
       the delay slot.This strange procedure is illustrated in Table 13.8. In the column labeled
       “normal branch,” we see a normal symbolic instruction machine-language program.
```


## PDF page 525

```text
Table 13.8 Normal and Delayed Branch

                                                                                          Optimized
 Address              Normal Branch                   Delayed Branch                    Delayed Branch

   100                LOAD         X, rA              LOAD         X, rA                LOAD     X, rA
   101                ADD          1, rA              ADD          1, rA                JUMP     105
   102                JUMP         105                JUMP         106                  ADD      1, rA
   103                ADD          rA, rB             NOOP                              ADD      rA, rB
   104                SUB          rC, rB             ADD          rA, rB               SUB      rC, rB
   105                STORE        rA, Z              SUB          rC, rB               STORE    rA, Z
   106                                                STORE        rA, Z


         After 102 is executed, the next instruction to be executed is 105. To regularize the
         pipeline, a NOOP is inserted after this branch. However, increased performance is
         achieved if the instructions at 101 and 102 are interchanged.
               Figure 13.7 shows the result. Figure 13.7a shows the traditional approach to
         pipelining, of the type discussed in Chapter 12 (e.g., see Figures 12.11 and 12.12).
                                                                   Time



                                            1   2          3        4           5   6     7
                  100 LOAD X, rA            I   E          D
                  101 ADD 1, rA                 I          E
                  102 JUMP 105                             I        E
                  103 ADD rA, rB                                    I           E
                  105 STORE rA, Z                                               I   E     D
                                                         (a) Traditional pipeline


                  100 LOAD X, rA            I   E          D
                  101 ADD 1, rA                 I          E
                  102 JUMP 106                             I        E
                  103 NOOP                                          I           E
                  106 STORE rA, Z                                               I   E     D

                                                (b) RISC pipeline with inserted NOOP


                  100 LOAD X, Ar            I   E          D
                  101 JUMP 105                  I          E
                  102 ADD 1, rA                            I        E
                  105 STORE rA, Z                                   I           E   D

                                                    (c) Reversed instructions
                  Figure 13.7 Use of the Delayed Branch
```


## PDF page 526

```text
The JUMP instruction is fetched at time 3. At time 4, the JUMP instruction is
executed at the same time that instruction 103 (ADD instruction) is fetched.
Because a JUMP occurs, which updates the program counter, the pipeline must be
cleared of instruction 103; at time 5, instruction 105, which is the target of the JUMP,
is loaded. Figure 13.7b shows the same pipeline handled by a typical RISC organiza-
tion. The timing is the same. However, because of the insertion of the NOOP in-
struction, we do not need special circuitry to clear the pipeline; the NOOP simply
executes with no effect. Figure 13.7c shows the use of the delayed branch. The
JUMP instruction is fetched at time 2, before the ADD instruction, which is fetched
at time 3. Note, however, that the ADD instruction is fetched before the execution
of the JUMP instruction has a chance to alter the program counter. Therefore, dur-
ing time 4, the ADD instruction is executed at the same time that instruction 105 is
fetched. Thus, the original semantics of the program are retained but one less clock
cycle is required for execution.
      This interchange of instructions will work successfully for unconditional
branches, calls, and returns. For conditional branches, this procedure cannot be
blindly applied. If the condition that is tested for the branch can be altered by the
immediately preceding instruction, then the compiler must refrain from doing the
interchange and instead insert a NOOP. Otherwise, the compiler can seek to insert a
useful instruction after the branch. The experience with both the Berkeley RISC
and IBM 801 systems is that the majority of conditional branch instructions can be
optimized in this fashion ([PATT82a], [RADI83]).
DELAYED LOAD A similar sort of tactic, called the delayed load, can be used on
LOAD instructions. On LOAD instructions, the register that is to be the target of
the load is locked by the processor. The processor then continues execution of
the instruction stream until it reaches an instruction requiring that register, at
which point it idles until the load is complete. If the compiler can rearrange
instructions so that useful work can be done while the load is in the pipeline, effi-
ciency is increased.




                                                            Loop Unrolling Simulator

LOOP UNROLLING Another compiler technique to improve instruction parallelism
is loop unrolling [BACO94]. Unrolling replicates the body of a loop some number of
times called the unrolling factor (u) and iterates by step u instead of step 1.
      Unrolling can improve the performance by
   • reducing loop overhead
   • increasing instruction parallelism by improving pipeline performance
   • improving register, data cache, or TLB locality
     Figure 13.8 illustrates all three of these improvements in an example. Loop
overhead is cut in half because two iterations are performed before the test and
```


## PDF page 527

```text
                     do i=2, n-1
                            a[i] = a[i] + a[i-1] * a[i+1]
                     end do

                                          (a) Original loop


                     do i=2, n-2, 2
                            a[i] = a[i] + a[i-1] * a[i+1]
                            a[i+1] = a[i+1] + a[i] * a[i+2]
                     end do

                     if (mod(n-2, 2) = i) then
                        a[n-1] = a[n-1] + a[n-2] * a[n]
                     end if

                                      (b) Loop unrolled twice
                   Figure 13.8   Loop unrolling


       branch at the end of the loop. Instruction parallelism is increased because the sec-
       ond assignment can be performed while the results of the first are being stored and
       the loop variables are being updated. If array elements are assigned to registers, reg-
       ister locality will improve because a[i] and a[i + 1] are used twice in the loop body,
       reducing the number of loads per iteration from three to two.
              As a final note, we should point out that the design of the instruction pipeline
       should not be carried out in isolation from other optimization techniques applied to
       the system. For example, [BRAD91b] shows that the scheduling of instructions for
       the pipeline and the dynamic allocation of registers should be considered together
       to achieve the greatest efficiency.


 13.6 MIPS R4000

       One of the first commercially available RISC chip sets was developed by MIPS
       Technology Inc. The system was inspired by an experimental system, also using the
       name MIPS, developed at Stanford [HENN84]. In this section we look at the MIPS
       R4000. It has substantially the same architecture and instruction set of the earlier
       MIPS designs: the R2000 and R3000. The most significant difference is that the
       R4000 uses 64 rather than 32 bits for all internal and external data paths and for ad-
       dresses, registers, and the ALU.
            The use of 64 bits has a number of advantages over a 32-bit architecture. It
       allows a bigger address space—large enough for an operating system to map more
       than a terabyte of files directly into virtual memory for easy access. With 1-terabyte
       and larger disk drives now common, the 4-gigabyte address space of a 32-bit ma-
       chine becomes limiting. Also, the 64-bit capacity allows the R4000 to process data
```


## PDF page 528

```text
such as IEEE double-precision floating-point numbers and character strings, up to
eight characters in a single action.
      The R4000 processor chip is partitioned into two sections, one containing the
CPU and the other containing a coprocessor for memory management. The proces-
sor has a very simple architecture. The intent was to design a system in which the in-
struction execution logic was as simple as possible, leaving space available for logic
to enhance performance (e.g., the entire memory-management unit).
      The processor supports thirty-two 64-bit registers. It also provides for up to
128 Kbytes of high-speed cache, half each for instructions and data. The relatively
large cache (the IBM 3090 provides 128 to 256 Kbytes of cache) enables the system
to keep large sets of program code and data local to the processor, off-loading the
main memory bus and avoiding the need for a large register file with the accompa-
nying windowing logic.

Instruction Set
Table 13.9 lists the basic instruction set for all MIPS R series processors. All proces-
sor instructions are encoded in a single 32-bit word format. All data operations are
register to register; the only memory references are pure load/store operations.
      The R4000 makes no use of condition codes. If an instruction generates a
condition, the corresponding flags are stored in a general-purpose register. This
avoids the need for special logic to deal with condition codes as they affect the
pipelining mechanism and the reordering of instructions by the compiler. Instead,
the mechanisms already implemented to deal with register-value dependencies
are employed. Further, conditions mapped onto the register files are subject to the
same compile-time optimizations in allocation and reuse as other values stored
in registers.
      As with most RISC-based machines, the MIPS uses a single 32-bit instruction
length. This single instruction length simplifies instruction fetch and decode, and it
also simplifies the interaction of instruction fetch with the virtual memory manage-
ment unit (i.e., instructions do not cross word or page boundaries). The three in-
struction formats (Figure 13.9) share common formatting of opcodes and register
references, simplifying instruction decode. The effect of more complex instructions
can be synthesized at compile time.
      Only the simplest and most frequently used memory-addressing mode is im-
plemented in hardware. All memory references consist of a 16-bit offset from a
32-bit register. For example, the “load word” instruction is of the form

                 lw r2, 128(r3) /* load word at address 128 offset from
                                register 3 into register 2

Each of the 32 general-purpose registers can be used as the base register. One register,
r0, always contains 0.
      The compiler makes use of multiple machine instructions to synthesize
typical addressing modes in conventional machines. Here is an example from
[CHOW87], which uses the instruction lui (load upper immediate). This instruction
loads the upper half of a register with a 16-bit immediate value, setting the lower
```


## PDF page 529

```text
Table 13.9 MIPS R-Series Instruction Set

   OP                Description                OP                  Description

              Load/Store Instructions      SLLV      Shift Left Logical Variable
 LB           Load Byte                    SRLV      Shift Right Logical Variable
 LBU          Load Byte Unsigned           SRAV      Shift Right Arithmetic Variable
 LH           Load Halfword                          Multiply/Divide Instructions
 LHU          Load Halfword Unsigned       MULT      Multiply
 LW           Load Word                    MULTU     Multiply Unsigned
 LWL          Load Word Left               DIV       Divide
 LWR          Load Word Right              DIVU      Divide Unsigned
 SB           Store Byte                   MFHI      Move From HI
 SH           Store Halfword               MTHI      Move To HI
 SW           Store Word                   MFLO      Move From LO
 SWL          Store Word Left              MTLO      Move To LO
 SWR          Store Word Right
                                                     Jump and Branch Instructions
              Arithmetic Instructions
                                           J         Jump
              (ALU Immediate)
                                           JAL       Jump and Link
 ADDI         Add Immediate
                                           JR        Jump to Register
 ADDIU        Add Immediate Unsigned
                                           JALR      Jump and Link Register
 SLTI         Set on Less Than Immediate
                                           BEQ       Branch on Equal
 SLTIU        Set on Less Than Immediate
                                           BNE       Branch on Not Equal
              Unsigned
                                           BLEZ      Branch on Less Than or Equal to Zero
 ANDI         AND Immediate
                                           BGTZ      Branch on Greater Than Zero
 ORI          OR Immediate
                                           BLTZ      Branch on Less Than Zero
 XORI         Exclusive-OR Immediate
                                           BGEZ      Branch on Greater Than or Equal to Zero
 LUI          Load Upper Immediate
                                           BLTZAL    Branch on Less Than Zero And Link
              Arithmetic Instructions
                                           BGEZAL    Branch on Greater Than or Equal to Zero
              (3-operand, R-type)
                                                     And Link
 ADD          Add
                                                     Coprocessor Instructions
 ADDU         Add Unsigned
                                           LWCz      Load Word to Coprocessor
 SUB          Subtract
                                           SWCz      Store Word to Coprocessor
 SUBU         Subtract Unsigned
                                           MTCz      Move To Coprocessor
 SLT          Set on Less Than
                                           MFCz      Move From Coprocessor
 SLTU         Set on Less Than Unsigned
                                           CTCz      Move Control To Coprocessor
 AND          AND
                                           CFCz      Move Control From Coprocessor
 OR           OR
                                           COPz      Coprocessor Operation
 XOR          Exclusive-OR
                                           BCzT      Branch on Coprocessor z True
 NOR          NOR
                                           BCzF      Branch on Coprocessor z False
              Shift Instructions
                                                     Special Instructions
 SLL          Shift Left Logical
                                           SYSCALL   System Call
 SRL          Shift Right Logical
                                           BREAK     Break
 SRA          Shift Right Arithmetic
```


## PDF page 530

```text
                               6           5         5                    16
           I-type          Operation      rs         rt                Immediate
        (immediate)

                               6                             26
          J-type           Operation                       Target
          (jump)

                               6          5          5            5       5           6
          R-type           Operation      rs         rt           rd     Shift     Function
         (register)


         Operation     Operation code
         rs            Source register specifier
         rt            Source/destination register specifier
         Immediate     Immediate, branch, or address displacement
         Target        Jump target address
         rd            Destination register specifier
         Shift         Shift amount
         Function      ALU/shift function specifier
        Figure 13.9 MIPS Instruction Formats


half to zero. Consider an assembly-language instruction that uses a 32-bit immedi-
ate argument

                      lw r2, #imm(r4)                     /* load word at address using a 32-bit
                                                          immediate offset #imm
                                                          /* offset from register 4 into register 2

     This instruction can be compiled into the following MIPS instructions

                      lui r1, #imm-hi                     /* where #imm-hi is the high-order
                                                          16 bits of #imm
                      addu r1, r1, r4                     /* add unsigned #imm-hi to r4 and
                                                          put in r1
                      lw r2, #imm-lo(r1)                  /* where #imm-lo is the low-order
                                                          16 bits of #imm

Instruction Pipeline
With its simplified instruction architecture, the MIPS can achieve very efficient
pipelining. It is instructive to look at the evolution of the MIPS pipeline, as it illus-
trates the evolution of RISC pipelining in general.
      The initial experimental RISC systems and the first generation of commercial
RISC processors achieve execution speeds that approach one instruction per system
clock cycle. To improve on this performance, two classes of processors have evolved
to offer execution of multiple instructions per clock cycle: superscalar and super-
pipelined architectures. In essence, a superscalar architecture replicates each of the
pipeline stages so that two or more instructions at the same stage of the pipeline can
be processed simultaneously. A superpipelined architecture is one that makes use of
```


## PDF page 531

```text
           more, and more fine-grained, pipeline stages. With more stages, more instructions
           can be in the pipeline at the same time, increasing parallelism.
                 Both approaches have limitations. With superscalar pipelining, dependencies
           between instructions in different pipelines can slow down the system. Also, over-
           head logic is required to coordinate these dependencies. With superpipelining, there
           is overhead associated with transferring instructions from one stage to the next.
                 Chapter 14 is devoted to a study of superscalar architecture. The MIPS R4000
           is a good example of a RISC-based superpipeline architecture.




                                                                      MIPS R3000 Five-Stage Pipeline Simulator

                 Figure 13.10a shows the instruction pipeline of the R3000. In the R3000, the
           pipeline advances once per clock cycle. The MIPS compiler is able to reorder in-
           structions to fill delay slots with code 70 to 90% of the time. All instructions follow
           the same sequence of five pipeline stages:
              • Instruction fetch
              • Source operand fetch from register file

       Clock Cycle

       1             2          1             2           1           2       1         2         1           2

             IF                       RD                        ALU               MEM                 WB

                     I-Cache                RF            ALU OP              D-Cache            WB
      ITLB                                 IDEC          DA       DTLB
                                            IA
  (a) Detailed R3000 pipeline

                                                                              IF       Instruction fetch
   Cycle          Cycle     Cycle          Cycle        Cycle     Cycle       RD       Read
                                                                              MEM      Memory access
                                                                              WB       Write back
   ITLB       I-Cache RF             ALU          DTLB D-Cache WB             I-Cache  Instruction cache access
                                                                              RF       Fetch operand from register
  (b) Modified R3000 pipeline with reduced latencies                          D-Cache  Data cache access
                                                                              ITLB     Instruction address translation
                                                                              IDEC     Instruction decode
   Cycle          Cycle     Cycle          Cycle        Cycle                 IA       Compute instruction address
                                                                              DA       Calculate data virtual address
   ITLB       RF          ALU       D-Cache        TC      WB                 DTLB  Data address translation
                                                                              TC       Data cache tag check
  (c) Optimized R3000 pipeline with parallel TLB and cache accesses
 Figure 13.10 Enhancing the R3000 Pipeline
```


## PDF page 532

```text
            • ALU operation or data operand address generation
            • Data memory reference
            • Write back into register file
              As illustrated in Figure 13.10a, there is not only parallelism due to pipelining but
        also parallelism within the execution of a single instruction.The 60-ns clock cycle is di-
        vided into two 30-ns stages. The external instruction and data access operations to the
        cache each require 60 ns, as do the major internal operations (OP, DA, IA). Instruc-
        tion decode is a simpler operation, requiring only a single 30-ns stage, overlapped with
        register fetch in the same instruction. Calculation of an address for a branch instruc-
        tion also overlaps instruction decode and register fetch, so that a branch at instruction
        i can address the ICACHE access of instruction i + 2. Similarly, a load at instruction i
        fetches data that are immediately used by the OP of instruction i + 1, while an
        ALU/shift result gets passed directly into instruction i + 1 with no delay. This tight
        coupling between instructions makes for a highly efficient pipeline.
              In detail, then, each clock cycle is divided into separate stages, denoted as f1
        and f2. The functions performed in each stage are summarized in Table 13.10.
              The R4000 incorporates a number of technical advances over the R3000. The
        use of more advanced technology allows the clock cycle time to be cut in half, to 30 ns,
        and for the access time to the register file to be cut in half. In addition, there is greater
        density on the chip, which enables the instruction and data caches to be incorporated
        on the chip. Before looking at the final R4000 pipeline, let us consider how the R3000
        pipeline can be modified to improve performance using R4000 technology.
              Figure 13.10b shows a first step. Remember that the cycles in this figure are half
        as long as those in Figure 13.10a. Because they are on the same chip, the instruction

Table 13.10 R3000 Pipeline Stages

 Pipeline
  Stage       Phase        Function

 IF          f1            Using the TLB, translate an instruction virtual address to a physical
                           address (after a branching decision).
 IF          f2            Send the physical address to the instruction address.
 RD          f1            Return instruction from instruction cache.
                           Compare tags and validity of fetched instruction.
 RD          f2            Decode instruction.
                           Read register file.
                           If branch, calculate branch target address.
 ALU         f1 +f2        If register-to-register operation, the arithmetic or logical operation is performed.
 ALU         f1            If a branch, decide whether the branch is to be taken or not.
                           If a memory reference (load or store), calculate data virtual address.
 ALU         f2            If a memory reference, translate data virtual address to physical using TLB.
 MEM         f1            If a memory reference, send physical address to data cache.
 MEM         f2            If a memory reference, return data from data cache, and check tags.
 WB          f1            Write to register file.
```


## PDF page 533

```text
       and data cache stages take only half as long; so they still occupy only one clock cycle.
       Again, because of the speedup of the register file access, register read and write still
       occupy only half of a clock cycle.
              Because the R4000 caches are on-chip, the virtual-to-physical address transla-
       tion can delay the cache access. This delay is reduced by implementing virtually
       indexed caches and going to a parallel cache access and address translation. Fig-
       ure 13.10c shows the optimized R3000 pipeline with this improvement. Because of the
       compression of events, the data cache tag check is performed separately on the next
       cycle after cache access. This check determines whether the data item is in the cache.
              In a superpipelined system, existing hardware is used several times per cycle
       by inserting pipeline registers to split up each pipe stage. Essentially, each super-
       pipeline stage operates at a multiple of the base clock frequency, the multiple de-
       pending on the degree of superpipelining. The R4000 technology has the speed and
       density to permit superpipelining of degree 2. Figure 13.11a shows the optimized
       R3000 pipeline using this superpipelining. Note that this is essentially the same dy-
       namic structure as Figure 13.10c.
              Further improvements can be made. For the R4000, a much larger and special-
       ized adder was designed. This makes it possible to execute ALU operations at twice
       the rate. Other improvements allow the execution of loads and stores at twice the
       rate. The resulting pipeline is shown in Figure 13.11b.
              The R4000 has eight pipeline stages, meaning that as many as eight instruc-
       tions can be in the pipeline at the same time. The pipeline advances at the rate of
       two stages per clock cycle. The eight pipeline stages are as follows:
          • Instruction fetch first half: Virtual address is presented to the instruction
            cache and the translation lookaside buffer.


              Clock Cycle
                                               φ2
              IC1     IC2           RF    ALU       ALU       DC1          DC2   TC1       TC2   WB
                      IC1           IC2   RF        ALU       ALU      DC1       DC2       TC1   TC2   WB
                              (a) Superpipelined implmentation of the optimized R3000 pipeline


              Clock Cycle
         φ1                 φ2 φ1              φ2 φ1               φ2 φ1              φ2
              IF       IS           RF    EX           DF     DS           TC    WB
                       IF           IS    RF           EX     DF           DS    TC        WB
                                           (b) R4000 pipeline


         IF = Instruction fetch first half              DC = Data cache
         IS = Instruction fetch second half             DF = Data cache first half
         RF = Fetch operands from register              DS = Data cache second half
         EX = Instruction execute                       TC = Tag check
         IC = Instruction cache
         Figure 13.11 Theoretical R3000 and Actual R4000 Superpipelines
```


## PDF page 534

```text
       • Instruction fetch second half: Instruction cache outputs the instruction and
         the TLB generates the physical address.
       • Register file: Three activities occur in parallel:
         • Instruction is decoded and check made for interlock conditions (i.e., this
            instruction depends on the result of a preceding instruction).
         • Instruction cache tag check is made.
         • Operands are fetched from the register file.
       • Instruction execute: One of three activities can occur:
         • If the instruction is a register-to-register operation, the ALU performs the
            arithmetic or logical operation.
         • If the instruction is a load or store, the data virtual address is calculated.
         • If the instruction is a branch, the branch target virtual address is calculated
            and branch conditions are checked.
       • Data cache first: Virtual address is presented to the data cache and TLB.
       • Data cache second: The TLB generates the physical address, and the data
         cache outputs the instruction.
       • Tag check: Cache tag checks are performed for loads and stores.
       • Write back: Instruction result is written back to register file.



13.7 SPARC

    SPARC (Scalable Processor Architecture) refers to an architecture defined by Sun
    Microsystems. Sun developed its own SPARC implementation but also licenses the
    architecture to other vendors to produce SPARC-compatible machines. The
    SPARC architecture is inspired by the Berkeley RISC I machine, and its instruction
    set and register organization is based closely on the Berkeley RISC model.

    SPARC Register Set
    As with the Berkeley RISC, the SPARC makes use of register windows. Each win-
    dow consists of 24 registers, and the total number of windows is implementation de-
    pendent and ranges from 2 to 32 windows. Figure 13.12 illustrates an implementation
    that supports 8 windows, using a total of 136 physical registers; as the discussion in
    Section 13.2 indicates, this seems a reasonable number of windows. Physical registers
    0 through 7 are global registers shared by all procedures. Each process sees logical
    registers 0 through 31. Logical registers 24 through 31, referred to as ins, are shared
    with the calling (parent) procedure; and logical registers 8 through 15, referred to as
    outs, are shared with any called (child) procedure. These two portions overlap with
    other windows. Logical registers 16 through 23, referred to as locals, are not shared
    and do not overlap with other windows. Again, as the discussion of Section 12.1 indi-
    cates, the availability of 8 registers for parameter passing should be adequate in most
    cases (e.g., see Table 13.4).
```


## PDF page 535

```text
               Physical
                                                   Logical registers
               registers
                                 Procedure A          Procedure B           Procedure C
          135                   R31A
           •                     •
           •      Ins            •     Ins
           •                     •
          128                   R24A
          127                   R23A
           •                     •
           •    Locals           • Locals
           •                     •
          120                   R16A
          119                   R15A                 R31B
           •                     •                     •
           •    Outs/Ins         •     Outs            •     Ins
           •                     •                     •
          112                   R8A                  R24B
          111                                        R23B
           •                                          •
           •    Locals                                • Locals
           •                                           •
          104                                        R16B
          103                                        R15B                  R31C
           •                                           •                    •
           •    Outs/Ins                               •    Outs            •      Ins
           •                                           •                    •
           96                                        R8B                   R24C
           95                                                              R23C
           •                                                                •
           •    Locals                                                      • Locals
           •                                                                •
           88                                                              R16C
           87                                                              R15C
           •                                                                •
           •     Outs                                                       •     Outs
           •                                                                •
           80                                                              R8C
                   •                    •                     •                     •
                   •                    •                     •                     •
                   •                    •                     •                     •
            7                   R7                    R7                   R7
           •                     •                     •                    •
           •    Globals          •   Globals           •   Globals          •    Globals
           •                     •                     •                    •
            0                   R0                    R0                   R0

         Figure 13.12 SPARC Register Window Layout with Three Procedures




             Figure 13.13 is another view of the register overlap. The calling procedure
       places any parameters to be passed in its outs registers; the called procedure treats
       these same physical registers as it ins registers. The processor maintains a current
       window pointer (CWP), located in the processor status register (PSR), that points to
       the window of the currently executing procedure. The window invalid mask (WIM),
       also in the PSR, indicates which windows are invalid.
             With the SPARC register architecture, it is usually not necessary to save and
       restore registers for a procedure call. The compiler is simplified because the com-
       piler need be concerned only with allocating the local registers for a procedure in
       an efficient manner and need not be concerned with register allocation between
       procedures.
```


## PDF page 536

```text
                                       CWP

                                                                                             WIM
                                                         w1
                                                         ins           w1
                                 w7
                                outs                                 locals
                                                w0    w0                         w1
                   w77                 w0     locals outs                       outs
                  locals               ins
                                                                      w2
                                                                      ins
                w7
                ins            w6                                        w2
                              outs                                     locals
                               w6                                         w2
                             locals                                      outs          w3
                                                                                       ins
                                 w6
                                 ins
                                                               w4                 w3
                       w5                      w4      w4      ins
                                                     locals                     locals
                      outs                    outs
                                w5
                              locals                                   w3
                                                                      outs
                                             w5
                                             ins


           Figure 13.13 Eight Register Windows Forming a Circular Stack
           in SPARC




Instruction Set
Table 13.11 lists the instructions for the SPARC architecture. Most of the instruc-
tions reference only register operands. Register-to-register instructions have three
operands and can be expressed in the form

                 Rd ; RS1 op S2

where Rd and RS1 are register references; S2 can refer either to a register or to a 13-
bit immediate operand. Register zero (R0) is hardwired with the value 0. This form
is well suited to typical programs, which have a high proportion of local scalars and
constants.
      The available ALU operations can be grouped as follows:
   • Integer addition (with or without carry)
   • Integer subtraction (with or without carry)
   • Bitwise Boolean AND, OR, XOR and their negations
   • Shift left logical, right logical, or right arithmetic
```


## PDF page 537

```text
Table 13.11 SPARC Instruction Set

    OP                       Description         OP              Description

          Load/Store Instructions                           Arithmetic Instructions
 LDSB              Load signed byte             ADD             Add
 LDSH              Load signed halfword         ADDCC           Add, set icc
 LDUB              Load unsigned byte           ADDX            Add with carry
 LDUH              Load unsigned halfword       ADDXCC          Add with carry, set icc
 LD                Load word                    SUB             Subtract
 LDD               Load doubleword              SUBCC           Subtract, set icc
 STB               Store byte                   SUBX            Subtract with carry
 STH               Store halfword               SUBXCC          Subtract with carry, set icc
 STD               Store word                   MULSCC          Multiply step, set icc
 STDD              Store doubleword                        Jump/Branch Instructions
             Shift Instructions                 BCC             Branch on condition
 SLL               Shift left logical           FBCC            Branch on floating-point condition
 SRL               Shift right logical          CBCC            Branch on coprocessor condition
 SRA               Shift right arithmetic       CALL            Call procedure
           Boolean Instructions                 JMPL            Jump and link
 AND               AND                          TCC             Trap on condition
 ANDCC             AND, set icc                 SAVE            Advance register window
 ANDN              NAND                         RESTORE         Move windows backward
 ANDNCC            NAND, set icc                RETT            Return from trap
 OR                OR                                      Miscellaneous Instructions
 ORCC              OR, set icc                  SETHI           Set high 22 bits
 ORN               NOR                          UNIMP           Unimplemented instruction (trap)
 ORNCC             NOR, set icc                 RD              Read a special register
 XOR               XOR                          WR              Write a special register
 XORCC             XOR, set icc                 IFLUSH          Instruction cache flush
 XNOR              Exclusive NOR
 XNORCC            Exclusive NOR, set icc




         All of these instructions, except the shifts, can optionally set the four condition
         codes (ZERO, NEGATIVE, OVERFLOW, CARRY). Signed integers are repre-
         sented in 32-bit twos complement form.
               Only simple load and store instructions reference memory. There are separate
         load and store instructions for word (32 bits), doubleword, halfword, and byte. For
         the latter two cases, there are instructions for loading these quantities as signed or
         unsigned numbers. Signed numbers are sign extended to fill out the 32-bit destina-
         tion register. Unsigned numbers are padded with zeros.
```


## PDF page 538

```text
Table 13.12 Synthesizing Other Addressing Modes with SPARC Addressing Modes

 Instruction Type             Addressing Mode                    Algorithm     SPARC Equivalent

 Register-to-register           Immediate                       operand = A         S2
 Load, store                    Direct                          EA = A              R0 + S2
 Register-to-register           Register                        EA = R              RS1, RS2
 Load, store                    Register Indirect               EA = (R)            RS1 + 0
 Load, store                    Displacement                    EA = (R) + A        RS1 + S2

 S2 = either a register operand or a 13-bit immediate operand


              The only available addressing mode, other than register, is a displacement
         mode. That is, the effective address (EA) of an operand consists of a displacement
         from an address contained in a register:
                                                EA = (RS1) + S2
                                             or EA = (RS1) + (RS2)
         depending on whether the second operand is immediate or a register reference. To
         perform a load or store, an extra stage is added to the instruction cycle. During the
         second stage, the memory address is calculated using the ALU; the load or store oc-
         curs in a third stage. This single addressing mode is quite versatile and can be used to
         synthesize other addressing modes, as indicated in Table 13.12.
               It is instructive to compare the SPARC addressing capability with that of the
         MIPS. The MIPS makes use of a 16-bit offset, compared with a 13-bit offset on the
         SPARC. On the other hand, the MIPS does not permit an address to be constructed
         from the contents of two registers.

         Instruction Format
         As with the MIPS R4000, SPARC uses a simple set of 32-bit instruction formats
         (Figure 13.14). All instructions begin with a 2-bit opcode. For most instructions, this
         is extended with additional opcode bits elsewhere in the format. For the Call in-
         struction, a 30-bit immediate operand is extended with two zero bits to the right to
         form a 32-bit PC-relative address in twos complement form. Instructions are aligned
         on a 32-bit boundary so that this form of addressing suffices.
               The Branch instruction includes a 4-bit condition field that corresponds to the
         four standard condition code bits, so that any combination of conditions can be tested.
         The 22-bit PC-relative address is extended with two zero bits on the right to form a
         24-bit twos complement relative address. An unusual feature of the Branch instruc-
         tion is the annul bit. When the annul bit is not set, the instruction after the branch is
         always executed, regardless of whether the branch is taken. This is the typical de-
         layed branch operation found on many RISC machines and described in Section
         13.5 (see Figure 13.7). However, when the annul bit is set, the instruction following
         the branch is executed only if the branch is taken. The processor suppresses the
         effect of that instruction even though it is already in the pipeline. This annul bit is
         useful because it makes it easier for the compiler to fill the delay slot following a
         conditional branch. The instruction that is the target of the branch can always be
```


## PDF page 539

```text
                                2                               30
                 Call format    Op                    PC-Relative displacement




                                2 1    4      3                          22
                    Branch      Op a Cond    Op2             PC-Relative displacement
                    format



                                2      5      3                          22
                    SETHI
                                Op    Dest   Op2                Immediate constant
                    format



                                2      5          6            5                9         5
                    Floating-
                      point     Op    Dest    Op3            Src-1            FP-op     Src-2
                     format


                                2      5          6            5     1          8         5
                                Op    Dest    Op3            Src-1   0    Ignored       Src-2
                    General
                    formats
                                Op    Dest    Op3            Src-1   1    Immediate constant


                 Figure 13.14 SPARC Instruction Formats


       put in the delay slot, because if the branch is not taken, the instruction can be an-
       nulled. The reason this technique is desirable is that conditional branches are gener-
       ally taken more than half the time.
              The SETHI instruction is a special instruction used to load or store a 32-bit
       value. This feature is needed to load and store addresses and large constants. The
       SETHI instruction sets the 22 high-order bits of a register with its 22-bit immediate
       operand, and zeros out the low-order 10 bits. An immediate constant of up to 13 bits
       can be specified in one of the general formats, and such an instruction could be used
       to fill in the remaining 10 bits of the register. A load or store instruction can also be
       used to achieve a direct addressing mode. To load a value from location K in memory,
       we could use the following SPARC instructions:

            sethi      %hi(K), %r8                    ;load high-order 22 bits of address of location
                                                      ;K into register r8
            ld         [%r8  %lo(K)], %r8            ;load contents of location K into r8

       The macros %hi and %lo are used to define immediate operands consisting of the
       appropriate address bits of a location. This use of SETHI is similar to the use of the
       lui instruction on the MIPS.
              The floating-point format is used for floating-point operations. Two source and
       one destination registers are designated.
```


## PDF page 540

```text
         Finally, all other operations, including loads, stores, arithmetic, and logical op-
   erations use one of the last two formats shown in Figure 13.14. One of the formats
   makes use of two source registers and a destination register, while the other uses
   one source register, one 13-bit immediate operand, and one destination register.



13.8 RISC VERSUS CISC CONTROVERSY

   For many years, the general trend in computer architecture and organization has
   been toward increasing processor complexity: more instructions, more address-
   ing modes, more specialized registers, and so on. The RISC movement repre-
   sents a fundamental break with the philosophy behind that trend. Naturally, the
   appearance of RISC systems, and the publication of papers by its proponents ex-
   tolling RISC virtues, led to a reaction from those involved in the design of CISC
   architectures.
         The work that has been done on assessing merits of the RISC approach can be
   grouped into two categories:
      • Quantitative: Attempts to compare program size and execution speed of pro-
        grams on RISC and CISC machines that use comparable technology
      • Qualitative: Examins issues such as high-level language support and optimum
        use of VLSI real estate
        Most of the work on quantitative assessment has been done by those working
   on RISC systems [PATT82b, HEAT84, PATT84], and it has been, by and large, fa-
   vorable to the RISC approach. Others have examined the issue and come away un-
   convinced [COLW85a, FLYN87, DAVI87]. There are several problems with
   attempting such comparisons [SERL86]:
      • There is no pair of RISC and CISC machines that are comparable in life-cycle
        cost, level of technology, gate complexity, sophistication of compiler, operating
        system support, and so on.
      • No definitive test set of programs exists. Performance varies with the program.
      • It is difficult to sort out hardware effects from effects due to skill in compiler
        writing.
      • Most of the comparative analysis on RISC has been done on “toy” machines
        rather than commercial products. Furthermore, most commercially available
        machines advertised as RISC possess a mixture of RISC and CISC character-
        istics. Thus, a fair comparison with a commercial, “pure-play” CISC machine
        (e.g., VAX, Pentium) is difficult.
         The qualitative assessment is, almost by definition, subjective. Several re-
   searchers have turned their attention to such an assessment [COLW85a, WALL85],
   but the results are, at best, ambiguous, and certainly subject to rebuttal [PATT85b]
   and, of course, counterrebuttal [COLW85b].
         In more recent years, the RISC versus CISC controversy has died down to a
   great extent.This is because there has been a gradual convergence of the technologies.
```


## PDF page 541

```text
        As chip densities and raw hardware speeds increase, RISC systems have become
        more complex. At the same time, in an effort to squeeze out maximum performance,
        CISC designs have focused on issues traditionally associated with RISC, such as an
        increased number of general-purpose registers and increased emphasis on instruction
        pipeline design.


 13.9 RECOMMENDED READING

        Two classic overview papers on RISC are [PATT85a] and [HENN84]. Another survey article
        is [STAL88]. Accounts of two pioneering RISC efforts are provided by [RADI83] and
        [PATT82a].
              [KANE92] covers the commercial MIPS machine in detail. [MIRA92] provides a good
        overview of the MIPS R4000. [BASH91] discusses the evolution from the R3000 pipeline to
        the R4000 superpipeline. The SPARC is covered in some detail in [DEWA90].


         BASH91 Bashteen, A.; Lui, I.; and Mullan, J. “A Superpipeline Approach to the MIPS
             Architecture.” Proceedings, COMPCON Spring ’91, February 1991.
         DEWA90 Dewar, R., and Smosna, M. Microprocessors: A Programmer’s View. New
             York: McGraw-Hill, 1990.
         HENN84 Hennessy, J. “VLSI Processor Architecture.” IEEE Transactions on Computers,
             December 1984.
         KANE92 Kane, G., and Heinrich, J. MIPS RISC Architecture. Englewood Cliffs, NJ:
             Prentice Hall, 1992.
         MIRA92 Mirapuri, S.; Woodacre, M.; and Vasseghi, N. “The MIPS R4000 Processor.”
             IEEE Micro, April 1992.
         PATT82a Patterson, D., and Sequin, C. “A VLSI RISC.” Computer, September 1982.
         PATT85a Patterson, D. “Reduced Instruction Set Computers.” Communications of the
             ACM. January 1985.
         RADI83 Radin, G. “The 801 Minicomputer.” IBM Journal of Research and Development,
             May 1983.
         STAL88 Stallings, W. “Reduced Instruction Set Computer Architecture.” Proceedings of
             the IEEE, January 1988.




13.10 KEY TERMS, REVIEW QUESTIONS, AND PROBLEMS

Key Terms

 complex instruction set         high-level language (HLL)       register file
    computer (CISC)              reduced instruction set         register window
 delayed branch                     computer (RISC)              SPARC
 delayed load
```


## PDF page 542

```text
Review Questions
13.1   What are some typical distinguishing characteristics of RISC organization?
13.2   Briefly explain the two basic approaches used to minimize register-memory opera-
       tions on RISC machines.
13.3   If a circular register buffer is used to handle local variables for nested procedures, de-
       scribe two approaches for handling global variables.
13.4   What are some typical characteristics of a RISC instruction set architecture?
13.5    What is a delayed branch?

Problems
13.1   Considering the call-return pattern in Figure 4.21, how many overflows and under-
       flows (each of which causes a register save/restore) will occur with a window size of
       a. 5?
       b. 8?
       c. 16?
13.2   In the discussion of Figure 13.2, it was stated that only the first two portions of a win-
       dow are saved or restored. Why is it not necessary to save the temporary registers?
13.3   We wish to determine the execution time for a given program using the various
       pipelining schemes discussed in Section 13.5. Let
                       N = number of executed instructions
                       D = number of memory accesses
                       J = number of jump instructions
       For the simple sequential scheme (Figure 13.6a), the execution time is 2N + D
       stages. Derive formulas for two-stage, three-stage, and four-stage pipelining.
13.4   Reorganize the code sequence in Figure 13.6d to reduce the number of NOOPs.
13.5   Consider the following code fragment in a high-level language:
                  for I in 1...100 loop
                      S ← S  Q(I).VAL
                  end loop;

       Assume that Q is an array of 32-byte records and the VAL field is in the first 4 bytes
       of each record. Using x86 code, we can compile this program fragment as follows:
                            MOV          ECX,1                 ;use register ECX to hold I
                  LP:       IMUL         EAX, ECX, 32          ;get offset in EAX
                            MOV          EBX, Q[EAX]           ;load VAL field
                            ADD          S, EBX                ;add to S
                            INC          ECX                   ;increment I
                            CMP          ECX, 101              :compare to 101
                            JNE          LP                    ;loop until I  100

       This program makes use of the IMUL instruction, which multiplies the second
       operand by the immediate value in the third operand and places the result in the first
       operand (see Problem 10.13). A RISC advocate would like to demonstrate that a
       clever compiler can eliminate unnecessarily complex instructions such as IMUL. Pro-
       vide the demonstration by rewriting the above x86 program without using the IMUL
       instruction.
13.6   Consider the following loop:
                  S : 0;
                  for K : 1 to 100 do
                          S :  S  K;
```


## PDF page 543

```text
               A straightforward translation of this into a generic assembly language would look
               something like this:
                                    LD           R1, 0                ;keep value of S in R1
                                    LD           R2,1                 ;keep value of K in R2
                          LP        SUB          R1, R1, R2           ;S : S  K
                                    BEQ          R2, 100, EXIT        ;done if K  100
                                    ADD          R2, R2, 1            ;else increment K
                                    JMP          LP                   ;back to start of loop

               A compiler for a RISC machine will introduce delay slots into this code so that the
               processor can employ the delayed branch mechanism. The JMP instruction is easy to
               deal with, because this instruction is always followed by the SUB instruction; there-
               fore, we can simply place a copy of the SUB instruction in the delay slot after the JMP.
               The BEQ presents a difficulty. We can’t leave the code as is, because the ADD in-
               struction would then be executed one too many times. Therefore, a NOP instruction is
               needed. Show the resulting code.
        13.7   A RISC machine may do both a mapping of symbolic registers to actual registers and
               a rearrangement of instructions for pipeline efficiency. An interesting question arises
               as to the order in which these two operations should be done. Consider the following
               program fragment:
                          LD       SR1, A             ;load A into symbolic register 1
                          LD       SR2, B             ;load B into symbolic register 2
                          ADD      SR3, SR1, SR2      ;add contents of SR1 and SR2 and store in SR3
                          LD       SR4, C
                          LD       SR5, D
                          ADD      SR6, SR4, SR5
               a. First do the register mapping and then any possible instruction reordering. How
                   many machine registers are used? Has there been any pipeline improvement?
               b. Starting with the original program, now do instruction reordering and then any
                   possible mapping. How many machine registers are used? Has there been any
                   pipeline improvement?
        13.8   Add entries for the following processors to Table 13.7:
               a. Pentium II
               b. ARM
        13.9   In many cases, common machine instructions that are not listed as part of the MIPS
               instruction set can be synthesized with a single MIPS instruction. Show this for the
               following:
               a. Register-to-register move
               b. Increment, decrement
               c. Complement
               d. Negate
               e. Clear
       13.10   A SPARC implementation has K register windows. What is the number N of physical
               registers?
       13.11   SPARC is lacking a number of instructions commonly found on CISC machines.
               Some of these are easily simulated using either register R0, which is always set to 0, or
               a constant operand. These simulated instructions are called pseudoinstructions and
               are recognized by the SPARC compiler. Show how to simulate the following
               pseudoinstructions, each with a single SPARC instruction. In all of these, src and dst
               refer to registers. (Hint: A store to R0 has no effect.)
               a. MOV src, dst                   d. NOT dst          g. DEC dst
               b. COMPARE src1, src2             e. NEG dst          h. CLR dst
               c. TEST src1                      f. INC dst          i. NOP
```


## PDF page 544

```text
13.12   Consider the following code fragment:
                  if K > 10
                       L : K  1
                  else
                       L : K  1;
        A straightforward translation of this statement into SPARC assembler could take the
        following form:
               sethi %hi(K), %r8                ;load high-order 22 bits of address of location
                                                ;K into register r8
               ld       [%r8  %lo(K)], %r8     ;load contents of location K into r8
               cmp      %r8, 10                 ;compare contents of r8 with 10
               ble      L1                      ;branch if (r8) 10
               nop
               sethi    %hi(K), %r9
               ld       [%r9  %lo(K)], %r9     ;load contents of location K into r9
               inc      %r9                     ;add 1 to (r9)
               sethi    %hi(L), %r10
               st       %r9, [%r10  %lo(L)]    ;store (r9) into location L
               b        L2
               nop
        L1:    sethi    %hi(K), %r11
               ld       [%r11  %lo(K)], %r12 ;load contents of location K into r12
               dec      %r12                  ;subtract 1 from (r12)
               sethi    %hi(L), %r13
               st       %r12, [%r13  %lo(L)] ;store (r12) into location L
        L2:
        The code contains a nop after each branch instruction to permit delayed branch
        operation.
        a. Standard compiler optimizations that have nothing to do with RISC machines are
           generally effective in being able to perform two transformations on the foregoing
           code. Notice that two of the loads are unnecessary and that the two stores can be
           merged if the store is moved to a different place in the code. Show the program
           after making these two changes.
        b. It is now possible to perform some optimizations peculiar to SPARC. The nop
           after the ble can be replaced by moving another instruction into that delay slot
           and setting the annul bit on the ble instruction (expressed as ble,a L1). Show the
           program after this change.
        c. There are now two unnecessary instructions. Remove these and show the result-
           ing program.
```
