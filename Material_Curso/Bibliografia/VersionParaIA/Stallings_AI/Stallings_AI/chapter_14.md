# Instruction-Level Parallelism and Superscalar Processors

Source: William Stallings, Computer Organization and Architecture, 8th edition (2010).


## PDF page 545

```text
                                           CHAPTER

INSTRUCTION-LEVEL PARALLELISM
AND SUPERSCALAR PROCESSORS
      14.1 Overview
                Superscalar versus Superpipelined
                Limitations
      14.2 Design Issues
                Instruction-Level Parallelism and Machine Parallelism
                Instruction Issue Policy
                Register Renaming
                Machine Parallelism
                Branch Prediction
                Superscalar Execution
                Superscalar Implementation
      14.3 Pentium 4
                Front End
                Out-of-Order Execution Logic
                Integer and Floating-Point Execution Units
      14.4 Arm Cortex-A8
                Instruction Fetch Unit
                Instruction Decode Unit
                Integer Execute Unit
                SIMD and Floating-Point Pipeline
      14.5 Recommended Reading
      14.6 Key Terms, Review Questions, and Problems


522
```


## PDF page 546

```text
    INSTRUCTION-LEVEL PARALLELISM AND SUPERSCALAR PROCESSORS                          523


                                KEY POINTS
 ◆ A superscalar processor is one in which multiple independent instruction
   pipelines are used. Each pipeline consists of multiple stages, so that each
   pipeline can handle multiple instructions at a time. Multiple pipelines intro-
   duce a new level of parallelism, enabling multiple streams of instructions to
   be processed at a time. A superscalar processor exploits what is known
   as instruction-level parallelism, which refers to the degree to which the
   instructions of a program can be executed in parallel.
 ◆ A superscalar processor typically fetches multiple instructions at a time and
   then attempts to find nearby instructions that are independent of one an-
   other and can therefore be executed in parallel. If the input to one instruction
   depends on the output of a preceding instruction, then the latter instruction
   cannot complete execution at the same time or before the former instruc-
   tion. Once such dependencies have been identified, the processor may issue
   and complete instructions in an order that differs from that of the original
   machine code.
 ◆ The processor may eliminate some unnecessary dependencies by the use of
   additional registers and the renaming of register references in the original
   code.
 ◆ Whereas pure RISC processors often employ delayed branches to maximize
   the utilization of the instruction pipeline, this method is less appropriate to
   a superscalar machine. Instead, most superscalar machines use traditional
   branch prediction methods to improve efficiency.



A superscalar implementation of a processor architecture is one in which common
instructions—integer and floating-point arithmetic, loads, stores, and conditional
branches—can be initiated simultaneously and executed independently. Such imple-
mentations raise a number of complex design issues related to the instruction pipeline.
       Superscalar design arrived on the scene hard on the heels of RISC architecture.
Although the simplified instruction set architecture of a RISC machine lends itself
readily to superscalar techniques, the superscalar approach can be used on either a
RISC or CISC architecture.
       Whereas the gestation period for the arrival of commercial RISC machines from
the beginning of true RISC research with the IBM 801 and the Berkeley RISC I was
seven or eight years, the first superscalar machines became commercially available
within just a year or two of the coining of the term superscalar. The superscalar ap-
proach has now become the standard method for implementing high-performance
microprocessors.
       In this chapter, we begin with an overview of the superscalar approach, contrast-
ing it with superpipelining. Next, we present the key design issues associated with su-
perscalar implementation. Then we look at several important examples of superscalar
architecture.
```


## PDF page 547

```text
 14.1 OVERVIEW

       The term superscalar, first coined in 1987 [AGER87], refers to a machine that is de-
       signed to improve the performance of the execution of scalar instructions. In most
       applications, the bulk of the operations are on scalar quantities. Accordingly, the su-
       perscalar approach represents the next step in the evolution of high-performance
       general-purpose processors.
             The essence of the superscalar approach is the ability to execute instructions inde-
       pendently and concurrently in different pipelines. The concept can be further exploited
       by allowing instructions to be executed in an order different from the program order.
       Figure 14.1 shows, in general terms, the superscalar approach. There are multiple func-
       tional units, each of which is implemented as a pipeline, which support parallel execu-
       tion of several instructions. In this example, two integer, two floating-point, and one
       memory (either load or store) operations can be executing at the same time.
             Many researchers have investigated superscalar-like processors, and their re-
       search indicates that some degree of performance improvement is possible. Table
       14.1 presents the reported performance advantages. The differences in the results
       arise from differences both in the hardware of the simulated machine and in the ap-
       plications being simulated.

                            Integer register file             Floating-point register file




             Pipelined
            functional
               units

                                                    Memory
            Figure 14.1   General Superscalar Organization


                                    Table 14.1 Reported Speedups
                                    of Superscalar-Like Machines

                                     Reference           Speedup

                                     [TJAD70]                1.8
                                     [KUCK77]                8
                                     [WEIS84]                1.58
                                     [ACOS86]                2.7
                                     [SOHI90]                1.8
                                     [SMIT89]                2.3
                                     [JOUP89b]               2.2
                                     [LEE91]                 7
```


## PDF page 548

```text
Superscalar versus Superpipelined
An alternative approach to achieving greater performance is referred to as super-
pipelining, a term first coined in 1988 [JOUP88]. Superpipelining exploits the fact
that many pipeline stages perform tasks that require less than half a clock cycle.Thus,
a doubled internal clock speed allows the performance of two tasks in one external
clock cycle. We have seen one example of this approach with the MIPS R4000.
      Figure 14.2 compares the two approaches. The upper part of the diagram illus-
trates an ordinary pipeline, used as a base for comparison. The base pipeline issues
one instruction per clock cycle and can perform one pipeline stage per clock cycle.


                                                                    Key:                Execute
                                                                        Ifetch Decode             Write




                                                                                   Simple 4-stage
                                                                                      pipeline
        Successive instructions




                                                                                   Superpipelined




                                                                                    Superscalar




                                  0   1        2      3      4      5        6      7        8        9
                                                                                  Time in base cycles
        Figure 14.2                       Comparison of Superscalar and Superpipeline Approaches
```


## PDF page 549

```text
       The pipeline has four stages: instruction fetch, operation decode, operation execu-
       tion, and result write back. The execution stage is crosshatched for clarity. Note that
       although several instructions are executing concurrently, only one instruction is in
       its execution stage at any one time.
             The next part of the diagram shows a superpipelined implementation that is
       capable of performing two pipeline stages per clock cycle. An alternative way of
       looking at this is that the functions performed in each stage can be split into two
       nonoverlapping parts and each can execute in half a clock cycle. A superpipeline im-
       plementation that behaves in this fashion is said to be of degree 2. Finally, the lowest
       part of the diagram shows a superscalar implementation capable of executing two
       instances of each stage in parallel. Higher-degree superpipeline and superscalar im-
       plementations are of course possible.
             Both the superpipeline and the superscalar implementations depicted in
       Figure 14.2 have the same number of instructions executing at the same time in the
       steady state. The superpipelined processor falls behind the superscalar processor at
       the start of the program and at each branch target.

       Limitations
       The superscalar approach depends on the ability to execute multiple instructions in par-
       allel.The term instruction-level parallelism refers to the degree to which, on average, the
       instructions of a program can be executed in parallel. A combination of compiler-based
       optimization and hardware techniques can be used to maximize instruction-level paral-
       lelism. Before examining the design techniques used in superscalar machines to increase
       instruction-level parallelism, we need to look at the fundamental limitations to paral-
       lelism with which the system must cope. [JOHN91] lists five limitations:
           • True data dependency
           • Procedural dependency
           • Resource conflicts
           • Output dependency
           • Antidependency
       We examine the first three of these limitations in the remainder of this section. A
       discussion of the last two must await some of the developments in the next section.
       TRUE DATA DEPENDENCY Consider the following sequence:1

                           ADD EAX, ECX ;load register EAX with the con-
                                         tents of ECX plus the contents
                                         of EAX
                           MOV EBX, EAX ;load EBX with the contents of EAX
       The second instruction can be fetched and decoded but cannot execute until the
       first instruction executes. The reason is that the second instruction needs data


       1
        For the Intel x86 assembly language, a semicolon starts a comment field.
```


## PDF page 550

```text
                                               Key:               Execute
                                                  Ifetch Decode             Write


        i0
                                                           No dependency
        i1




        i0
                                                           Data dependency
        i1
                                                           (i1 uses data computed by i0)



        i0
                                                           Procedural dependency
 i1/branch
        i2
        i3
        i4
        i5




        i0
                                                           Resource conflict
        i1
                                                           (i0 and i1 use the same
                                                           functional unit)
             0   1      2       3         4   5        6         7        8        9
                                                               Time in base cycles
 Figure 14.3 Effect of Dependencies


produced by the first instruction. This situation is referred to as a true data depen-
dency (also called flow dependency or write after read [WAR] dependency).
      Figure 14.3 illustrates this dependency in a superscalar machine of degree 2.With
no dependency, two instructions can be fetched and executed in parallel. If there is a
data dependency between the first and second instructions, then the second instruction
is delayed as many clock cycles as required to remove the dependency. In general, any
instruction must be delayed until all of its input values have been produced.
      In a simple pipeline, such as illustrated in the upper part of Figure 14.2, the
aforementioned sequence of instructions would cause no delay. However, consider
the following, in which one of the loads is from memory rather than from a register:
                 MOV    EAX,        eff   ;load register EAX with the con-
                                            tents of effective memory ad-
                                            dress eff
                 MOV    EBX,    EAX       ;load EBX with the contents of EAX
```


## PDF page 551

```text
             A typical RISC processor takes two or more cycles to perform a load from
       memory when the load is a cache hit. It can take tens or even hundreds of cycles for
       a cache miss on all cache levels, because of the delay of an off-chip memory access.
       One way to compensate for this delay is for the compiler to reorder instructions so
       that one or more subsequent instructions that do not depend on the memory load
       can begin flowing through the pipeline. This scheme is less effective in the case of a
       superscalar pipeline: The independent instructions executed during the load are
       likely to be executed on the first cycle of the load, leaving the processor with noth-
       ing to do until the load completes.
       PROCEDURAL DEPENDENCIES As was discussed in Chapter 12, the presence of
       branches in an instruction sequence complicates the pipeline operation. The instruc-
       tions following a branch (taken or not taken) have a procedural dependency on the
       branch and cannot be executed until the branch is executed. Figure 14.3 illustrates
       the effect of a branch on a superscalar pipeline of degree 2.
             As we have seen, this type of procedural dependency also affects a scalar
       pipeline. The consequence for a superscalar pipeline is more severe, because a
       greater magnitude of opportunity is lost with each delay.
             If variable-length instructions are used, then another sort of procedural de-
       pendency arises. Because the length of any particular instruction is not known, it
       must be at least partially decoded before the following instruction can be fetched.
       This prevents the simultaneous fetching required in a superscalar pipeline. This is
       one of the reasons that superscalar techniques are more readily applicable to a
       RISC or RISC-like architecture, with its fixed instruction length.
       RESOURCE CONFLICT A resource conflict is a competition of two or more instruc-
       tions for the same resource at the same time. Examples of resources include memo-
       ries, caches, buses, register-file ports, and functional units (e.g., ALU adder).
              In terms of the pipeline, a resource conflict exhibits similar behavior to a data
       dependency (Figure 14.3). There are some differences, however. For one thing, re-
       source conflicts can be overcome by duplication of resources, whereas a true data
       dependency cannot be eliminated. Also, when an operation takes a long time to com-
       plete, resource conflicts can be minimized by pipelining the appropriate functional unit.


 14.2 DESIGN ISSUES

       Instruction-Level Parallelism and Machine Parallelism
       [JOUP89a] makes an important distinction between the two related concepts of
       instruction-level parallelism and machine parallelism. Instruction-level parallelism
       exists when instructions in a sequence are independent and thus can be executed in
       parallel by overlapping.
             As an example of the concept of instruction-level parallelism, consider the fol-
       lowing two code fragments [JOUP89b]:

                        Load R1 ← R2                Add R3 ← R3, “1”
                        Add R3 ← R3, “1”            Add R4 ← R3, R2
                        Add R4 ← R4, R2             Store [R4] ← R0
```


## PDF page 552

```text
The three instructions on the left are independent, and in theory all three could be
executed in parallel. In contrast, the three instructions on the right cannot be exe-
cuted in parallel because the second instruction uses the result of the first, and the
third instruction uses the result of the second.
      The degree of instruction-level parallelism is determined by the frequency of
true data dependencies and procedural dependencies in the code. These factors, in
turn, are dependent on the instruction set architecture and on the application.
Instruction-level parallelism is also determined by what [JOUP89a] refers to as op-
eration latency: the time until the result of an instruction is available for use as an
operand in a subsequent instruction. The latency determines how much of a delay a
data or procedural dependency will cause.
      Machine parallelism is a measure of the ability of the processor to take advan-
tage of instruction-level parallelism. Machine parallelism is determined by the num-
ber of instructions that can be fetched and executed at the same time (the number
of parallel pipelines) and by the speed and sophistication of the mechanisms that
the processor uses to find independent instructions.
      Both instruction-level and machine parallelism are important factors in en-
hancing performance. A program may not have enough instruction-level parallelism
to take full advantage of machine parallelism. The use of a fixed-length instruction
set architecture, as in a RISC, enhances instruction-level parallelism. On the other
hand, limited machine parallelism will limit performance no matter what the nature
of the program.

Instruction Issue Policy
As was mentioned, machine parallelism is not simply a matter of having multiple in-
stances of each pipeline stage.The processor must also be able to identify instruction-
level parallelism and orchestrate the fetching, decoding, and execution of instructions
in parallel. [JOHN91] uses the term instruction issue to refer to the process of initi-
ating instruction execution in the processor’s functional units and the term
instruction issue policy to refer to the protocol used to issue instructions. In general,
we can say that instruction issue occurs when instruction moves from the decode
stage of the pipeline to the first execute stage of the pipeline.
      In essence, the processor is trying to look ahead of the current point of execu-
tion to locate instructions that can be brought into the pipeline and executed. Three
types of orderings are important in this regard:

   • The order in which instructions are fetched
   • The order in which instructions are executed
   • The order in which instructions update the contents of register and memory
     locations

      The more sophisticated the processor, the less it is bound by a strict relation-
ship between these orderings. To optimize utilization of the various pipeline ele-
ments, the processor will need to alter one or more of these orderings with respect
to the ordering to be found in a strict sequential execution. The one constraint on
the processor is that the result must be correct. Thus, the processor must accommo-
date the various dependencies and conflicts discussed earlier.
```


## PDF page 553

```text
             In general terms, we can group superscalar instruction issue policies into the
       following categories:
          • In-order issue with in-order completion
          • In-order issue with out-of-order completion
          • Out-of-order issue with out-of-order completion
       IN-ORDER ISSUE WITH IN-ORDER COMPLETION The simplest instruction issue
       policy is to issue instructions in the exact order that would be achieved by sequential
       execution (in-order issue) and to write results in that same order (in-order comple-
       tion). Not even scalar pipelines follow such a simple-minded policy. However, it is use-
       ful to consider this policy as a baseline for comparing more sophisticated approaches.
              Figure 14.4a gives an example of this policy. We assume a superscalar pipeline
       capable of fetching and decoding two instructions at a time, having three separate
       functional units (e.g., two integer arithmetic and one floating-point arithmetic), and
       having two instances of the write-back pipeline stage. The example assumes the fol-
       lowing constraints on a six-instruction code fragment:
          • I1 requires two cycles to execute.
          • I3 and I4 conflict for the same functional unit.
          • I5 depends on the value produced by I4.
          • I5 and I6 conflict for a functional unit.
             Instructions are fetched two at a time and passed to the decode unit. Because
       instructions are fetched in pairs, the next two instructions must wait until the pair of
       decode pipeline stages has cleared. To guarantee in-order completion, when there is
       a conflict for a functional unit or when a functional unit requires more than one
       cycle to generate a result, the issuing of instructions temporarily stalls.
             In this example, the elapsed time from decoding the first instruction to writing
       the last results is eight cycles.
       IN-ORDER ISSUE WITH OUT-OF-ORDER COMPLETION Out-of-order completion
       is used in scalar RISC processors to improve the performance of instructions that
       require multiple cycles. Figure 14.4b illustrates its use on a superscalar processor. In-
       struction I2 is allowed to run to completion prior to I1. This allows I3 to be completed
       earlier, with the net result of a savings of one cycle.
             With out-of-order completion, any number of instructions may be in the exe-
       cution stage at any one time, up to the maximum degree of machine parallelism
       across all functional units. Instruction issuing is stalled by a resource conflict, a data
       dependency, or a procedural dependency.
             In addition to the aforementioned limitations, a new dependency, which we re-
       ferred to earlier as an output dependency (also called write after write (WAW) depen-
       dency), arises. The following code fragment illustrates this dependency (op represents
       any operation):
                        I1: R3 ← R3 op R5
                        I2: R4 ← R3 + 1
                        I3: R3 ← R5 + 1
                        I4: R7 ← R3 op R4
```


## PDF page 554

```text
   Decode                   Execute                Write            Cycle
  I1    I2                                                           1
  I3    I4             I1     I2                                     2
  I3    I4             I1                                            3
        I4                            I3           I1     I2         4
  I5    I6                            I4                             5
        I6                    I5                   I3     I4         6
                              I6                                     7
                                                   I5     I6         8

                        (a) In-order issue and in-order completion

   Decode                   Execute                Write            Cycle
  I1    I2                                                           1
  I3    I4             I1     I2                                     2
        I4             I1             I3           I2                3
  I5    I6                            I4           I1     I3         4
        I6                    I5                   I4                5
                              I6                   I5                6
                                                   I6                7

                      (b) In-order issue and out-of-order completion

   Decode             Window                    Execute                Write          Cycle
  I1    I2                                                                             1
  I3    I4              I1, I2             I1     I2                                   2
  I5    I6              I3, I4             I1             I3           I2              3
                      I4, I5, I6                  I6      I4           I1   I3         4
                          I5                      I5                   I4   I6         5
                                                                       I5              6

                   (c) Out-of-order issue and out-of-order completion
Figure 14.4 Superscalar Instruction Issue and Completion Policies


       Instruction I2 cannot execute before instruction I1, because it needs the result
in register R3 produced in I1; this is an example of a true data dependency, as de-
scribed in Section 14.1. Similarly, I4 must wait for I3, because it uses a result pro-
duced by I3. What about the relationship between I1 and I3? There is no data
dependency here, as we have defined it. However, if I3 executes to completion prior
to I1, then the wrong value of the contents of R3 will be fetched for the execution of
I4. Consequently, I3 must complete after I1 to produce the correct output values. To
ensure this, the issuing of the third instruction must be stalled if its result might later
be overwritten by an older instruction that takes longer to complete.
```


## PDF page 555

```text
             Out-of-order completion requires more complex instruction issue logic than
       in-order completion. In addition, it is more difficult to deal with instruction inter-
       rupts and exceptions. When an interrupt occurs, instruction execution at the current
       point is suspended, to be resumed later. The processor must assure that the resump-
       tion takes into account that, at the time of interruption, instructions ahead of the in-
       struction that caused the interrupt may already have completed.
       OUT-OF-ORDER ISSUE WITH OUT-OF-ORDER COMPLETION With in-order
       issue, the processor will only decode instructions up to the point of a dependency or
       conflict. No additional instructions are decoded until the conflict is resolved. As a
       result, the processor cannot look ahead of the point of conflict to subsequent in-
       structions that may be independent of those already in the pipeline and that may be
       usefully introduced into the pipeline.
             To allow out-of-order issue, it is necessary to decouple the decode and execute
       stages of the pipeline. This is done with a buffer referred to as an instruction window.
       With this organization, after a processor has finished decoding an instruction, it is placed
       in the instruction window.As long as this buffer is not full, the processor can continue to
       fetch and decode new instructions. When a functional unit becomes available in the ex-
       ecute stage, an instruction from the instruction window may be issued to the execute
       stage.Any instruction may be issued, provided that (1) it needs the particular functional
       unit that is available, and (2) no conflicts or dependencies block this instruction.
             The result of this organization is that the processor has a lookahead capability,
       allowing it to identify independent instructions that can be brought into the execute
       stage. Instructions are issued from the instruction window with little regard for their
       original program order. As before, the only constraint is that the program execution
       behaves correctly.
             Figures 14.4c illustrates this policy. During each of the first three cycles, two in-
       structions are fetched into the decode stage. During each cycle, subject to the constraint
       of the buffer size, two instructions move from the decode stage to the instruction win-
       dow. In this example, it is possible to issue instruction I6 ahead of I5 (recall that I5 de-
       pends on I4, but I6 does not). Thus, one cycle is saved in both the execute and
       write-back stages, and the end-to-end savings, compared with Figure 14.4b, is one cycle.
             The instruction window is depicted in Figure 14.4c to illustrate its role. How-
       ever, this window is not an additional pipeline stage. An instruction being in the win-
       dow simply implies that the processor has sufficient information about that instruction
       to decide when it can be issued.
             The out-of-order issue, out-of-order completion policy is subject to the same con-
       straints described earlier.An instruction cannot be issued if it violates a dependency or
       conflict. The difference is that more instructions are available for issuing, reducing the
       probability that a pipeline stage will have to stall. In addition, a new dependency, which
       we referred to earlier as an antidependency (also called read after write (RAW) de-
       pendency), arises. The code fragment considered earlier illustrates this dependency:

                         I1: R3 ← R3 op R5
                         I2: R4 ← R3 + 1
                         I3: R3 ← R5 + 1
                         I4: R7 ← R3 op R4
```


## PDF page 556

```text
      Instruction I3 cannot complete execution before instruction I2 begins execu-
tion and has fetched its operands. This is so because I3 updates register R3, which is
a source operand for I2. The term antidependency is used because the constraint is
similar to that of a true data dependency, but reversed: Instead of the first instruc-
tion producing a value that the second instruction uses, the second instruction de-
stroys a value that the first instruction uses.




                                                          Reorder Buffer Simulator
                                                   Tomasulo’s Algorithm Simulator
                                    Alternative Simulation of Tomasulo’s Algorithm

      One common technique that is used to support out-of-order completion is the
reorder buffer. The reorder buffer is temporary storage for results completed out of
order that are then committed to the register file in program order. A related con-
cept is Tomasulo’s algorithm. Appendix I examines these concepts.

Register Renaming
When out-of-order instruction issuing and/or out-of-order instruction completion
are allowed, we have seen that this gives rise to the possibility of WAW dependen-
cies and WAR dependencies. These dependencies differ from RAW data dependen-
cies and resource conflicts, which reflect the flow of data through a program and the
sequence of execution. WAW dependencies and WAR dependencies, on the other
hand, arise because the values in registers may no longer reflect the sequence of val-
ues dictated by the program flow.
        When instructions are issued in sequence and complete in sequence, it is possi-
ble to specify the contents of each register at each point in the execution. When out-
of-order techniques are used, the values in registers cannot be fully known at each
point in time just from a consideration of the sequence of instructions dictated by
the program. In effect, values are in conflict for the use of registers, and the proces-
sor must resolve those conflicts by occasionally stalling a pipeline stage.
        Antidependencies and output dependencies are both examples of storage con-
flicts. Multiple instructions are competing for the use of the same register locations,
generating pipeline constraints that retard performance. The problem is made more
acute when register optimization techniques are used (as discussed in Chapter 13),
because these compiler techniques attempt to maximize the use of registers, hence
maximizing the number of storage conflicts.
        One method for coping with these types of storage conflicts is based on a
traditional resource-conflict solution: duplication of resources. In this context,
the technique is referred to as register renaming. In essence, registers are allocat-
ed dynamically by the processor hardware, and they are associated with the val-
ues needed by instructions at various points in time. When a new register value is
created (i.e., when an instruction executes that has a register as a destination
```


## PDF page 557

```text
       operand), a new register is allocated for that value. Subsequent instructions that
       access that value as a source operand in that register must go through a renaming
       process: the register references in those instructions must be revised to refer to the
       register containing the needed value. Thus, the same original register reference in
       several different instructions may refer to different actual registers, if different
       values are intended.
             Let us consider how register renaming could be used on the code fragment we
       have been examining:

                        I1: R3b ← R3a op R5a
                        I2: R4b ← R3b + 1
                        I3: R3c ← R5a + 1
                        I4: R7b ← R3c op R4b

              The register reference without the subscript refers to the logical register refer-
       ence found in the instruction. The register reference with the subscript refers to a
       hardware register allocated to hold a new value. When a new allocation is made for
       a particular logical register, subsequent instruction references to that logical register
       as a source operand are made to refer to the most recently allocated hardware reg-
       ister (recent in terms of the program sequence of instructions).
              In this example, the creation of register R3c in instruction I3 avoids the RAW
       dependency on the second instruction and the output dependency on the first in-
       struction, and it does not interfere with the correct value being accessed by I4. The
       result is that I3 can be issued immediately; without renaming, I3 cannot be issued
       until the first instruction is complete and the second instruction is issued.




                                                                     Scoreboarding Simulator

             An alternative to register renaming is a scoreboarding. In essence, scoreboard-
       ing is a bookkeeping technique that allows instructions to execute whenever they
       are not dependent on previous instructions and no structural hazards are present.
       See Appendix I for a discussion.

       Machine Parallelism
       In the preceding, we have looked at three hardware techniques that can be used
       in a superscalar processor to enhance performance: duplication of resources, out-
       of-order issue, and renaming. One study that illuminates the relationship among
       these techniques was reported in [SMIT89]. The study made use of a simulation
       that modeled a machine with the characteristics of the MIPS R2000, augmented
       with various superscalar features. A number of different program sequences were
       simulated.
```


## PDF page 558

```text
                                                                               8     16     32
                                                           Window size
                                                          (construction)


                  Without renaming                                     With renaming
Speedup                                            Speedup

 4                                                   4




 3                                                   3




 2                                                   2




 1                                                   1




 0                                                   0
          base     ld/st    alu      both                 base     ld/st       alu   both
Figure 14.5 Speedups of Various Machine Organizations without Procedural Dependencies




                 Figure 14.5 shows the results. In each of the graphs, the vertical axis corre-
          sponds to the mean speedup of the superscalar machine over the scalar machine. The
          horizontal axis shows the results for four alternative processor organizations.
          The base machine does not duplicate any of the functional units, but it can issue in-
          structions out of order. The second configuration duplicates the load/store functional
          unit that accesses a data cache. The third configuration duplicates the ALU, and the
          fourth configuration duplicates both load/store and ALU. In each graph, results are
          shown for instruction window sizes of 8, 16, and 32 instructions, which dictates
          the amount of lookahead the processor can do. The difference between the two
          graphs is that, in the second, register renaming is allowed. This is equivalent to saying
          that the first graph reflects a machine that is limited by all dependencies, whereas the
          second graph corresponds to a machine that is limited only by true dependencies.
                 The two graphs, combined, yield some important conclusions. The first is that
          it is probably not worthwhile to add functional units without register renaming.
          There is some slight improvement in performance, but at the cost of increased
          hardware complexity. With register renaming, which eliminates antidependencies
          and output dependencies, noticeable gains are achieved by adding more functional
          units. Note, however, that there is a significant difference in the amount of gain
          achievable between using an instruction window of 8 versus a larger instruction
          window. This indicates that if the instruction window is too small, data dependen-
          cies will prevent effective utilization of the extra functional units; the processor
```


## PDF page 559

```text
       must be able to look quite far ahead to find independent instructions to utilize the
       hardware more fully.




                                   Pipeline with Static Vs. Dynamic Scheduling—Simulator

       Branch Prediction
       Any high-performance pipelined machine must address the issue of dealing with
       branches. For example, the Intel 80486 addressed the problem by fetching both the
       next sequential instruction after a branch and speculatively fetching the branch tar-
       get instruction. However, because there are two pipeline stages between prefetch
       and execution, this strategy incurs a two-cycle delay when the branch gets taken.
              With the advent of RISC machines, the delayed branch strategy was ex-
       plored. This allows the processor to calculate the result of conditional branch in-
       structions before any unusable instructions have been prefetched. With this
       method, the processor always executes the single instruction that immediately
       follows the branch. This keeps the pipeline full while the processor fetches a new
       instruction stream.
              With the development of superscalar machines, the delayed branch strategy
       has less appeal. The reason is that multiple instructions need to execute in the delay
       slot, raising several problems relating to instruction dependencies. Thus, superscalar
       machines have returned to pre-RISC techniques of branch prediction. Some, like
       the PowerPC 601, use a simple static branch prediction technique. More sophisticat-
       ed processors, such as the PowerPC 620 and the Pentium 4, use dynamic branch pre-
       diction based on branch history analysis.

       Superscalar Execution
       We are now in a position to provide an overview of superscalar execution of pro-
       grams; this is illustrated in Figure 14.6. The program to be executed consists of a lin-
       ear sequence of instructions. This is the static program as written by the programmer
       or generated by the compiler. The instruction fetch process, which includes branch
       prediction, is used to form a dynamic stream of instructions. This stream is examined
       for dependencies, and the processor may remove artificial dependencies. The proces-
       sor then dispatches the instructions into a window of execution. In this window,
       instructions no longer form a sequential stream but are structured according to their
       true data dependencies. The processor performs the execution stage of each instruc-
       tion in an order determined by the true data dependencies and hardware resource
       availability. Finally, instructions are conceptually put back into sequential order and
       their results are recorded.
             The final step mentioned in the preceding paragraph is referred to as
       committing, or retiring, the instruction. This step is needed for the following reason.
       Because of the use of parallel, multiple pipelines, instructions may complete in an
```


## PDF page 560

```text
                                      Instruction           Instruction
                                       dispatch                issue
                Instruction fetch
                  and branch                                              Instruction   Instruction
   Static          prediction                                              execution    reorder and
  program                                                                                 commit




                                                    Window of
                                                    execution
Figure 14.6 Conceptual Depiction of Superscalar Processing




      order different from that shown in the static program. Further, the use of branch
      prediction and speculative execution means that some instructions may complete
      execution and then must be abandoned because the branch they represent is not
      taken. Therefore, permanent storage and program-visible registers cannot be updat-
      ed immediately when instructions complete execution. Results must be held in some
      sort of temporary storage that is usable by dependent instructions and then made
      permanent when it is determined that the sequential model would have executed
      the instruction.

      Superscalar Implementation
      Based on our discussion so far, we can make some general comments about the
      processor hardware required for the superscalar approach. [SMIT95] lists the fol-
      lowing key elements:
            • Instruction fetch strategies that simultaneously fetch multiple instructions,
              often by predicting the outcomes of, and fetching beyond, conditional branch
              instructions. These functions require the use of multiple pipeline fetch and
              decode stages, and branch prediction logic.
            • Logic for determining true dependencies involving register values, and mech-
              anisms for communicating these values to where they are needed during
              execution.
            • Mechanisms for initiating, or issuing, multiple instructions in parallel.
            • Resources for parallel execution of multiple instructions, including multiple
              pipelined functional units and memory hierarchies capable of simultaneously
              servicing multiple memory references.
            • Mechanisms for committing the process state in correct order.
```


## PDF page 561

```text
 14.3 PENTIUM 4

                              Although the concept of superscalar design is generally associated with the RISC ar-
                              chitecture, the same superscalar principles can be applied to a CISC machine. Perhaps
                              the most notable example of this is the Pentium. The evolution of superscalar concepts
                              in the Intel line is interesting to note. The 386 is a traditional CISC nonpipelined ma-
                              chine.The 486 introduced the first pipelined x86 processor, reducing the average latency
                              of integer operations from between two and four cycles to one cycle, but still limited to
                              executing a single instruction each cycle, with no superscalar elements. The original
                              Pentium had a modest superscalar component, consisting of the use of two separate in-
                              teger execution units. The Pentium Pro introduced a full-blown superscalar design.
                              Subsequent Pentium models have refined and enhanced the superscalar design.
                                    A general block diagram of the Pentium 4 was shown in Figure 4.18. Figure
                              14.7 depicts the same structure in a way more suitable for the pipeline discussion in
                              this section. The operation of the Pentium 4 can be summarized as follows:
                                1. The processor fetches instructions from memory in the order of the static
                                   program.
                                2. Each instruction is translated into one or more fixed-length RISC instructions,
                                   known as micro-operations, or micro-ops.



                                                                                L2 Cache and control
 3.2 GB/s System interface




                                                                 BTB                                                                                     Store
                                                                                                                                                         AGU
                                                                                                                                 Integer register file



                                                                                                                                                         Load
                                                                                                                                                         AGU
                                                                                                                                                         ALU
                                                                                                                                                         ALU
                                                                                                                                                         ALU        L1 D-Cache and D-TLB
                                    BTB & I-TLB




                                                                                        Rename/alloc
                                                  Fetch/decode




                                                                                                       op Queues
                                                                  Trace cache




                                                                                                                    Schedulers




                                                                                                                                                         ALU
                                                                                                                                 FP Register file




                                                                                                                                                         FP move
                                                                                                                                                         FP store

                                                                                                                                                          FMul
                                                                                                                                                          Fadd
                                                                 code
                                                                                                                                                          MMX
                                                                 ROM
AGU  address generation unit
BTB  branch target buffer
D-TLB  data translation lookaside buffer
I-TLB  instruction translation lookaside buffer
Figure 14.7 Pentium 4 Block Diagram
```


## PDF page 562

```text
 1      2       3     4     5      6     7    8    9     10      11    12    13     14     15    16   17    18     19    20
 TC Nxt IP      TC Fetch   Drive Alloc   Rename   Que    Sch     Sch   Sch   Disp   Disp   RF    RF   Ex   Flgs   Br Ck Drive



     TC Next IP  trace cache next instruction pointer         Rename  register renaming        RF  register file
     TC Fetch  trace cache fetch                              Que  micro-op queuing            Ex  execute
     Alloc  allocate                                          Sch  micro-op scheduling         Flgs  flags
                                                               Disp  Dispatch                   Br Ck  branch check
Figure 14.8 Pentium 4 Pipeline


               3. The processor executes the micro-ops on a superscalar pipeline organization, so
                  that the micro-ops may be executed out of order.
               4. The processor commits the results of each micro-op execution to the proces-
                  sor’s register set in the order of the original program flow.
                   In effect, the Pentium 4 architecture consists of an outer CISC shell with an
             inner RISC core. The inner RISC micro-ops pass through a pipeline with at least
             20 stages (Figure 14.8); in some cases, the micro-op requires multiple execution
             stages, resulting in an even longer pipeline. This contrasts with the five-stage
             pipeline (Figure 12.21) used on the earlier Intel x86 processors and on the Pentium.
                   We now trace the operation of the Pentium 4 pipeline, using Figure 14.9 to
             illustrate its operation.

             Front End
             GENERATION OF MICRO-OPS The Pentium 4 organization includes an in-order
             front end (Figure 14.9a) that can be considered outside the scope of the pipeline de-
             picted in Figure 14.8. This front end feeds into an L1 instruction cache, called the
             trace cache, which is where the pipeline proper begins. Usually, the processor oper-
             ates from the trace cache; when a trace cache miss occurs, the in-order front end
             feeds new instructions into the trace cache.
                   With the aid of the branch target buffer and the instruction lookaside buffer
             (BTB & I-TLB), the fetch/decode unit fetches Pentium 4 machine instructions from
             the L2 cache 64 bytes at a time. As a default, instructions are fetched sequentially, so
             that each L2 cache line fetch includes the next instruction to be fetched. Branch pre-
             diction via the BTB & I-TLB unit may alter this sequential fetch operation. The
             ITLB translates the linear instruction pointer address given it into physical address-
             es needed to access the L2 cache. Static branch prediction in the front-end BTB is
             used to determine which instructions to fetch next.
                   Once instructions are fetched, the fetch/decode unit scans the bytes to deter-
             mine instruction boundaries; this is a necessary operation because of the variable
             length of x86 instructions. The decoder translates each machine instruction into
             from one to four micro-ops, each of which is a 118-bit RISC instruction. Note for
             comparison that most pure RISC machines have an instruction length of just 32 bits.
             The longer micro-op length is required to accommodate the more complex Pentium
             operations. Nevertheless, the micro-ops are easier to manage than the original in-
             structions from which they derive.
                   The generated micro-ops are stored in the trace cache.
```


## PDF page 563

```text
                                 L2 Cache and control                                                                                                                    L2 Cache and control

                                BTB                                                                       AGU                                                           BTB                                                                       AGU




                                                                                             Integer RF




                                                                                                                                                                                                                                     Integer RF
                                                                                                          AGU                                                                                                                                     AGU




                                                                                                                L1 D-Cache and D-TLB




                                                                                                                                                                                                                                                        L1 D-Cache and D-TLB
                                                                                                          ALU                                                                                                                                     ALU

                                                                                                          ALU                                                                                                                                     ALU
 BTB & I-TLB




                                                                                                                                       BTB & I-TLB
                                                    Rename/alloc




                                                                                                                                                                                            Rename/alloc
               Fetch/decode




                                                                                                                                                     Fetch/decode
                                                                   op Queues




                                                                                                                                                                                                           op Queues
                                 Trace cache




                                                                                                                                                                         Trace cache
                                                                                Schedulers




                                                                                                                                                                                                                        Schedulers
                                                                                                          ALU                                                                                                                                     ALU

                                                                                                          ALU                                                                                                                                     ALU




                                                                                             FP RF




                                                                                                                                                                                                                                     FP RF
                                                                                                          Fms                                                                                                                                     Fms


                                ROM                                                                       Fop                                                          ROM                                                                        Fop


                                 (a) Generation of micro-ops                                                                                                        (b) Trace cache next instruction pointer


                                 L2 Cache and control                                                                                                                    L2 Cache and control

                                BTB                                                                       AGU                                                           BTB                                                                       AGU
                                                                                             Integer RF




                                                                                                                                                                                                                                     Integer RF
                                                                                                          AGU                                                                                                                                     AGU
                                                                                                                L1 D-Cache and D-TLB




                                                                                                                                                                                                                                                        L1 D-Cache and D-TLB
                                                                                                          ALU                                                                                                                                     ALU

                                                                                                          ALU                                                                                                                                     ALU
 BTB & I-TLB




                                                                                                                                       BTB & I-TLB
                                                    Rename/alloc




                                                                                                                                                                                            Rename/alloc
               Fetch/decode




                                                                                                                                                     Fetch/decode
                                                                   op Queues




                                                                                                                                                                                                           op Queues
                                 Trace cache




                                                                                                                                                                         Trace cache
                                                                                Schedulers




                                                                                                                                                                                                                        Schedulers
                                                                                                          ALU                                                                                                                                     ALU

                                                                                                          ALU                                                                                                                                     ALU
                                                                                             FP RF




                                                                                                                                                                                                                                     FP RF
                                                                                                          Fms                                                                                                                                     Fms


                                ROM                                                                       Fop                                                          ROM                                                                        Fop


                                               (c) Trace cache fetch                                                                                                                           (d) Drive


                                 L2 Cache and control                                                                                                                    L2 Cache and control

                                BTB                                                                       AGU                                                           BTB                                                                       AGU
                                                                                             Integer RF




                                                                                                                                                                                                                                     Integer RF


                                                                                                          AGU                                                                                                                                     AGU
                                                                                                                L1 D-Cache and D-TLB




                                                                                                                                                                                                                                                        L1 D-Cache and D-TLB
                                                                                                          ALU                                                                                                                                     ALU

                                                                                                          ALU                                                                                                                                     ALU
 BTB & I-TLB




                                                                                                                                       BTB & I-TLB
                                                    Rename/alloc




                                                                                                                                                                                            Rename/alloc
               Fetch/decode




                                                                                                                                                     Fetch/decode
                                                                   op Queues




                                                                                                                                                                                                           op Queues
                                 Trace cache




                                                                                                                                                                         Trace cache
                                                                                Schedulers




                                                                                                                                                                                                                        Schedulers




                                                                                                          ALU                                                                                                                                     ALU

                                                                                                          ALU                                                                                                                                     ALU
                                                                                             FP RF




                                                                                                                                                                                                                                     FP RF




                                                                                                          Fms                                                                                                                                     Fms


                                ROM                                                                       Fop                                                          ROM                                                                        Fop


                                (e) Allocate; register renaming                                                                                                                        (f) Micro-op queuing
Figure 14.9 Pentium Pipeline Operation


                              TRACE CACHE NEXT INSTRUCTION POINTER The first two pipeline stages
                              (Figure 14.9b) deal with the selection of instructions in the trace cache and in-
                              volve a separate branch prediction mechanism from that described in the previ-
                              ous section. The Pentium 4 uses a dynamic branch prediction strategy based on
                              the history of recent executions of branch instructions. A branch target buffer
```


## PDF page 564

```text
                                L2 Cache and control                                                                                                             L2 Cache and control

                               BTB                                                                     AGU                                                       BTB                                                                         AGU




                                                                                          Integer RF




                                                                                                                                                                                                                                Integer RF
                                                                                                       AGU                                                                                                                                   AGU




                                                                                                             L1 D-Cache and D-TLB




                                                                                                                                                                                                                                                   L1 D-Cache and D-TLB
                                                                                                       ALU                                                                                                                                   ALU

                                                                                                       ALU                                                                                                                                   ALU
BTB & I-TLB




                                                                                                                                    BTB & I-TLB
                                                 Rename/alloc




                                                                                                                                                                                      Rename/alloc
              Fetch/decode




                                                                                                                                                  Fetch/decode
                                                                op Queues




                                                                                                                                                                                                      op Queues
                                Trace cache




                                                                                                                                                                  Trace cache
                                                                             Schedulers




                                                                                                                                                                                                                   Schedulers
                                                                                                       ALU                                                                                                                                   ALU

                                                                                                       ALU                                                                                                                                   ALU




                                                                                          FP RF




                                                                                                                                                                                                                                FP RF
                                                                                                       Fms                                                                                                                                   Fms


                               ROM                                                                     Fop                                                       ROM                                                                         Fop


                                          (g) Micro-op scheduling                                                                                                                    (h) Dispatch


                                L2 Cache and control                                                                                                             L2 Cache and control

                               BTB                                                                     AGU                                                       BTB                                                                         AGU
                                                                                          Integer RF




                                                                                                                                                                                                                                Integer RF
                                                                                                       AGU                                                                                                                                   AGU
                                                                                                             L1 D-Cache and D-TLB




                                                                                                                                                                                                                                                   L1 D-Cache and D-TLB
                                                                                                       ALU                                                                                                                                   ALU

                                                                                                       ALU                                                                                                                                   ALU
BTB & I-TLB




                                                                                                                                    BTB & I-TLB
                                                 Rename/alloc




                                                                                                                                                                                      Rename/alloc
              Fetch/decode




                                                                                                                                                  Fetch/decode
                                                                op Queues




                                                                                                                                                                                                      op Queues
                                Trace cache




                                                                                                                                                                  Trace cache
                                                                             Schedulers




                                                                                                                                                                                                                   Schedulers
                                                                                                       ALU                                                                                                                                   ALU

                                                                                                       ALU                                                                                                                                   ALU
                                                                                          FP RF




                                                                                                                                                                                                                                FP RF
                                                                                                       Fms                                                                                                                                   Fms


                               ROM                                                                     Fop                                                       ROM                                                                         Fop


                                              (i) Register file                                                                                                                   (j) Execute; flags


                                L2 Cache and control                                                                                                             L2 Cache and control

                               BTB                                                                     AGU                                                       BTB                                                                         AGU
                                                                                          Integer RF




                                                                                                                                                                                                                                Integer RF


                                                                                                       AGU                                                                                                                                   AGU
                                                                                                             L1 D-Cache and D-TLB




                                                                                                                                                                                                                                                   L1 D-Cache and D-TLB
                                                                                                       ALU                                                                                                                                   ALU

                                                                                                       ALU                                                                                                                                   ALU
BTB & I-TLB




                                                                                                                                    BTB & I-TLB
                                                 Rename/alloc




                                                                                                                                                                                      Rename/alloc
              Fetch/decode




                                                                                                                                                  Fetch/decode
                                                                op Queues




                                                                                                                                                                                                      op Queues
                                Trace cache




                                                                                                                                                                  Trace cache
                                                                             Schedulers




                                                                                                                                                                                                                   Schedulers




                                                                                                       ALU                                                                                                                                   ALU

                                                                                                       ALU                                                                                                                                   ALU
                                                                                          FP RF




                                                                                                                                                                                                                                FP RF




                                                                                                       Fms                                                                                                                                   Fms


                               ROM                                                                     Fop                                                       ROM                                                                         Fop


                                              (k) Branch check                                                                                                                  (l) Branch check result
Figure 14.9 Continued


                             (BTB) is maintained that caches information about recently encountered branch
                             instructions. Whenever a branch instruction is encountered in the instruction
                             stream, the BTB is checked. If an entry already exists in the BTB, then the in-
                             struction unit is guided by the history information for that entry in determining
                             whether to predict that the branch is taken. If a branch is predicted, then the
```


## PDF page 565

```text
       branch destination address associated with this entry is used for prefetching the
       branch target instruction.
             Once the instruction is executed, the history portion of the appropriate entry
       is updated to reflect the result of the branch instruction. If this instruction is not rep-
       resented in the BTB, then the address of this instruction is loaded into an entry in
       the BTB; if necessary, an older entry is deleted.
             The description of the preceding two paragraphs fits, in general terms, the
       branch prediction strategy used on the original Pentium model, as well as the later
       Pentium models, including Pentium 4. However, in the case of the Pentium, a rela-
       tively simple 2-bit history scheme is used. The later Pentium models have much
       longer pipelines (20 stages for the Pentium 4 compared with 5 stages for the Pen-
       tium) and therefore the penalty for misprediction is greater. Accordingly, the later
       Pentium models use a more elaborate branch prediction scheme with more history
       bits to reduce the misprediction rate.
             The Pentium 4 BTB is organized as a four-way set-associative cache with
       512 lines. Each entry uses the address of the branch as a tag. The entry also in-
       cludes the branch destination address for the last time this branch was taken and
       a 4-bit history field. Thus use of four history bits contrasts with the 2 bits used in
       the original Pentium and used in most superscalar processors. With 4 bits, the
       Pentium 4 mechanism can take into account a longer history in predicting
       branches. The algorithm that is used is referred to as Yeh’s algorithm [YEH91].
       The developers of this algorithm have demonstrated that it provides a significant
       reduction in misprediction compared to algorithms that use only 2 bits of history
       [EVER98].
             Conditional branches that do not have a history in the BTB are predicted
       using a static prediction algorithm, according to the following rules:

          • For branch addresses that are not IP relative, predict taken if the branch is a
            return and not taken otherwise.
          • For IP-relative backward conditional branches, predict taken. This rule reflects
            the typical behavior of loops.
          • For IP-relative forward conditional branches, predict not taken.

       TRACE CACHE FETCH The trace cache (Figure 14.9c) takes the already-decoded
       micro-ops from the instruction decoder and assembles them in to program-ordered
       sequences of micro-ops called traces. Micro-ops are fetched sequentially from the
       trace cache, subject to the branch prediction logic.
             A few instructions require more than four micro-ops. These instructions are
       transferred to microcode ROM, which contains the series of micro-ops (five or more)
       associated with a complex machine instruction. For example, a string instruction may
       translate into a very large (even hundreds), repetitive sequence of micro-ops. Thus,
       the microcode ROM is a microprogrammed control unit in the sense discussed in
       Part Four. After the microcode ROM finishes sequencing micro-ops for the current
       Pentium instruction, fetching resumes from the trace cache.

       DRIVE The fifth stage (Figure 14.9d) of the Pentium 4 pipeline delivers decoded in-
       structions from the trace cache to the rename/allocator module.
```


## PDF page 566

```text
Out-of-Order Execution Logic
This part of the processor reorders micro-ops to allow them to execute as quickly as
their input operands are ready.

ALLOCATE The allocate stage (Figure 14.9e) allocates resources required for exe-
cution. It performs the following functions:

    • If a needed resource, such as a register, is unavailable for one of the three
      micro-ops arriving at the allocator during a clock cycle, the allocator stalls
      the pipeline.
    • The allocator allocates a reorder buffer (ROB) entry, which tracks the
      completion status of one of the 126 micro-ops that could be in process at
      any time.2
    • The allocator allocates one of the 128 integer or floating-point register entries
      for the result data value of the micro-op, and possibly a load or store buffer
      used to track one of the 48 loads or 24 stores in the machine pipeline.
    • The allocator allocates an entry in one of the two micro-op queues in front of
      the instruction schedulers.

      The ROB is a circular buffer that can hold up to 126 micro-ops and also con-
tains the 128 hardware registers. Each buffer entry consists of the following fields:

    • State: Indicates whether this micro-op is scheduled for execution, has been
      dispatched for execution, or has completed execution and is ready for
      retirement.
    • Memory Address: The address of the Pentium instruction that generated the
      micro-op.
    • Micro-op: The actual operation.
    • Alias Register: If the micro-op references one of the 16 architectural registers,
      this entry redirects that reference to one of the 128 hardware registers.

      Micro-ops enter the ROB in order. Micro-ops are then dispatched from the
ROB to the Dispatch/Execute unit out of order. The criterion for dispatch is that the
appropriate execution unit and all necessary data items required for this micro-op
are available. Finally, micro-ops are retired from the ROB in order. To accomplish
in-order retirement, micro-ops are retired oldest first after each micro-op has been
designated as ready for retirement.

REGISTER RENAMING The rename stage (Figure 14.9e) remaps references to the
16 architectural registers (8 floating-point registers, plus EAX, EBX, ECX, EDX,
ESI, EDI, EBP, and ESP) into a set of 128 physical registers. The stage removes false
dependencies caused by a limited number of architectural registers while preserving
the true data dependencies (reads after writes).


2
 See Appendix I for a discussion of reorder buffers.
```


## PDF page 567

```text
       MICRO-OP QUEUING After resource allocation and register renaming, micro-ops
       are placed in one of two micro-op queues (Figure 14.9f), where they are held until
       there is room in the schedulers. One of the two queues is for memory operations
       (loads and stores) and the other for micro-ops that do not involve memory refer-
       ences. Each queue obeys a FIFO (first-in-first-out) discipline, but no order is main-
       tained between queues. That is, a micro-op may be read out of one queue out of
       order with respect to micro-ops in the other queue. This provides greater flexibility
       to the schedulers.

       MICRO-OP SCHEDULING AND DISPATCHING The schedulers (Figure 14.9g) are
       responsible for retrieving micro-ops from the micro-op queues and dispatching
       these for execution. Each scheduler looks for micro-ops in whose status indicates
       that the micro-op has all of its operands. If the execution unit needed by that
       micro-op is available, then the scheduler fetches the micro-op and dispatches it to
       the appropriate execution unit (Figure 14.9h). Up to six micro-ops can be dis-
       patched in one cycle. If more than one micro-op is available for a given execution
       unit, then the scheduler dispatches them in sequence from the queue. This is a sort
       of FIFO discipline that favors in-order execution, but by this time the instruction
       stream has been so rearranged by dependencies and branches that it is substan-
       tially out of order.
              Four ports attach the schedulers to the execution units. Port 0 is used for both
       integer and floating-point instructions, with the exception of simple integer opera-
       tions and the handling of branch mispredictions, which are allocated to Port 1. In ad-
       dition, MMX execution units are allocated between these two ports. The remaining
       ports are for memory loads and stores.

       Integer and Floating-Point Execution Units
       The integer and floating-point register files are the source for pending operations by
       the execution units (Figure 14.9i). The execution units retrieve values from the reg-
       ister files as well as from the L1 data cache (Figure 14.9j). A separate pipeline stage
       is used to compute flags (e.g., zero, negative); these are typically the input to a
       branch instruction.
              A subsequent pipeline stage performs branch checking (Figure 14.9k). This
       function compares the actual branch result with the prediction. If a branch predic-
       tion turns out to have been wrong, then there are micro-operations in various stages
       of processing that must be removed from the pipeline. The proper branch destina-
       tion is then provided to the Branch Predictor during a drive stage (Figure 14.9l),
       which restarts the whole pipeline from the new target address.



 14.4 ARM CORTEX-A8

       Recent implementations of the ARM architecture have seen the introduction of su-
       perscalar techniques in the instruction pipeline. In this section, we focus on the ARM
       Cortex-A8, which provides a good example of a RISC-based superscalar design.
```


## PDF page 568

```text
                                                     13-stage integer pipeline


              2 stages                             5 stages                                                                   6 stages




                    Branch mispredict
                                                                                                              Instruction execute and Load/Store
                                                         Replay               Instruction register writeback

        Instruction fetch                    Instruction decode                                                        ALU pipe

              L1                                                                                                                            L1




                                                                               Architectural
                                                                                                                       MUL pipe 0




                                                                                register file
 I-side                   Prefetch                                                                                                                   D-side
             cache                       Decode &        Dependency                                                                        cache
   L1                       and                                                                                                                       L1
           interface                     sequencer        check and                                                    ALU pipe 1        interface
 RAM                       branch                                                                                                                    RAM
                                                            issue
                         prediction
                                                                                                                       Load/store
              TLB                                                                                                      pipe 0 or 1         TLB




 L2                                                           NEON unit                                               NEON register writeback
cache      Instruction, data, NEON and preload
                       engine buffers
                                                                                                                                Integer ALU pipe
                                                                                                NEON register file
                                   L2 cache                                                                                     Integer MUL pipe
    Arbitration                 pipeline control                  NEON
                                                                instruction                                                     Ingeger shift pipe
                                                                  decode
  Fill and eviction                                                                                                         non-IEEE FP ADD pipe
        queue                                                                                                               non-IEEE FP MUL pipe
                             L2 cache      L2 cache
     Bus                    data RAM       tag RAM
                Write                                                                                                      IEEE floating-point engine
  interface                                                        Load and store
                buffer
 unit (BIU)                                                         data queue                                              Load/store permute pipe




                                                                  3 stages             1 stage                                       6 stages


                                                                                                    10-stage SIMD pipeline
Figure 14.10 Architectural Block Diagram of ARM Cortex-A8



                 The Cortex-A8 is in the ARM family of processors that ARM refers to as ap-
           plication processors. An ARM application processor is an embedded processor run-
           ning complex operating systems for wireless, consumer and imaging applications.
           The Cortex-A8 targets a wide variety of mobile and consumer applications includ-
           ing mobile phones, set-top boxes, gaming consoles and automotive navigation/
           entertainment systems.
                 Figure 14.10 shows a logical view of the Cortex-A8 architecture, emphasizing
           the flow of instructions among functional units. The main instruction flow is through
           three functional units that implement a dual, in-order-issue, 13-stage pipeline. The
```


## PDF page 569

```text
      F0           F1                                   F2                         D0            D1            D2            D3             D4
   Branch
  mispredict                                                                                                  Replay


                  RAM                                    12-                      Early       Decode                      Score
      AGU                                                                                                      Dec
                   +                                    entry                    decode        /seq                       board
                                                                                                              queue                      Final
                  TLB                                   fetch                                                               +
                                                                                                              read/                     decode
                                                        queue                     Early                                   issue
                                                                                                              write
                                                                                 decode       Decode                      logic
                  BTB
                  GHB
                   RS
                                                                                                              Pending and
                                                                                                              replay queue

      (a) Instruction fetch pipeline                                                                  (b) Instruction decode pipeline


                                                                                               Branch
                                                                                              mispredict Replay

                         E0                                      E1           E2            E3           E4            E5


                                                                Shift        ALU           SAT           BP            WB          ALU/
                                                                                                                                  multiply
                          Architectural register file




                                                                MUL          MUL          MUL                                      pipe 0
                                                                                                        ACC            WB
            INST 0                                               1            2            3


            INST 1
                                                                                                                                   ALU
                                                                Shift        ALU           SAT           BP            WB
                                                                                                                                   pipe 1



                                                                             RAM          Format          L2                  Load/store
                                                                AGU           +                                        WB
                                                                             TLB          forward       update                pipe 0 or 1



                                                                (c) Instruction execute and load/store pipeline
  Figure 14.11 ARM Cortex-A8 Integer Pipeline


         Cortex designers decided to stay with in-order issue to keep additional power re-
         quired to a minimum. Out-of-order issue and retire can require extensive amounts
         of logic consuming extra power.
               Figure 14.11 shows the details of the main Cortex-A8 pipeline. There is a
         separate unit for SIMD (single-instruction-multiple-data) unit that implements a
         10-stage pipeline.

         Instruction Fetch Unit
         The instruction fetch unit predicts the instruction stream, fetches instructions from the
         L1 instruction cache, and places the fetched instructions into a buffer for consumption
```


## PDF page 570

```text
                                                          14.4 /ARM CORTEX-A8         547
by the decode pipeline. The instruction fetch unit also includes the L1 instruction
cache. Because there can be several unresolved branches in the pipeline, instruction
fetches are speculative, meaning there is no guarantee that they are executed. A
branch or exceptional instruction in the code stream can cause a pipeline flush, dis-
carding the currently fetched instructions. The instruction fetch unit can fetch up to
four instructions per cycle, and goes through the following stages:
      F0 The address generation unit (AGU) generates a new virtual address. Nor-
      mally, this address is the next address sequentially from the preceding fetch
      address. The address can also be a branch target address provided by a branch
      prediction for a previous instruction. F0 is not counted as part of the 13-stage
      pipeline, because ARM processors have traditionally defined instruction
      cache access as the first stage.
      F1 The calculated address is used to fetch instructions from the L1 instruction
      cache. In parallel, the fetch address is used to access the branch prediction arrays
      to determine if the next fetch address should be based on a branch prediction.
      F3 Instruction data are placed into the instruction queue. If an instruction
      results in branch prediction, the new target address is sent to the address gen-
      eration unit.
      To minimize the branch penalties typically associated with a deeper pipeline, the
Cortex-A8 processor implements a two-level global history branch predictor, consist-
ing of the branch target buffer (BTB) and the global history buffer (GHB).These data
structures are accessed in parallel with instruction fetches.The BTB indicates whether
or not the current fetch address will return a branch instruction and its branch target
address. It contains 512 entries. On a hit in the BTB a branch is predicted and the
GHB is accessed. The GHB consists of 4096 2-bit counters that encode the strength
and direction information of branches.The GHB is indexed by 10-bit history of the di-
rection of the last ten branches encountered and 4 bits of the PC. In addition to the dy-
namic branch predictor, a return stack is used to predict subroutine return addresses.
The return stack has eight 32-bit entries that store the link register value in r14 and the
ARM or Thumb state of the calling function. When a return-type instruction is pre-
dicted taken, the return stack provides the last pushed address and state.
      The instruction fetch unit can fetch and queue up to 12 instructions. It issues
instructions to the decode unit two at a time. The queue enables the instruction fetch
unit to prefetch ahead of the rest of the integer pipeline and build up a backlog of
instructions ready for decoding.

Instruction Decode Unit
The instruction decode unit decodes and sequences all ARM and Thumb instructions.
It has a dual pipeline structure, called pipe0 and pipe1, so that two instructions can
progress through the unit at a time. When two instructions are issued from the instruc-
tion decode pipeline, pipe0 will always contain the older instruction in program order.
This means that if the instruction in pipe0 cannot issue, then the instruction in pipe1
will not issue. All issued instructions progress in order down the execution pipeline
with results written back into the register file at the end of the execution pipeline. This
in-order instruction issue and retire prevents WAR hazards and keeps tracking of
```


## PDF page 571

```text
       WAW hazards and recovery from flush conditions straightforward.Thus, the main con-
       cern of the instruction decode pipeline is the prevention of RAW hazards.
             Each instruction goes through five stages of processing.
              D0 Thumb instructions are decompressed into 32-bit ARM instructions. A
              preliminary decode function is performed.
              D1 The instruction decode function is completed.
              D2 This stage writes instructions into and read instructions from the pending/
              replay queue structure.
              D3 This stage contains the instruction scheduling logic. A scoreboard predicts
              register availability using static scheduling techniques.3 Hazard checking is
              also done at this stage.
              D4 Performs the final decode for all the control signals required by the inte-
              ger execute and load/store units.
             In the first two stages, the instruction type, the source and destination operands,
       and resource requirements for the instruction are determined. A few less commonly
       used instructions are referred to as multicycle instructions. The D1 stage breaks these
       instructions down into multiple instruction opcodes that are sequenced individually
       through the execution pipeline.
             The pending queue serves two purposes. First, it prevents a stall signal from
       D3 from rippling any further up the pipeline. Second, by buffering instructions,
       there should always be two instructions available for the dual pipeline. In the case
       where only one instruction is issued, the pending queue enables two instructions to
       proceed down the pipeline together, even if they were originally sent from the fetch
       unit in different cycles.
             The replay operation is designed to deal with the effects of the memory system
       on instruction timing. Instructions are statically scheduled in the D3 stage based on
       a prediction of when the source operand will be available. Any stall from the mem-
       ory system can result in the minimum of an 8-cycle delay. This 8-cycle delay mini-
       mum is balanced with the minimum number of possible cycles to receive data from
       the L2 cache in the case of an L1 load miss. Table 14.2 gives the most common cases
       that can result in an instruction replay because of a memory system stall.
             To deal with these stalls, a recovery mechanism is used to flush all subsequent
       instructions in the execution pipeline and reissue (replay) them. To support replay,
       instructions are copied into the replay queue before they are issued and removed as
       they write back their results and retire. If a replay signal is issued instructions are re-
       trieved from the replay queue and reenter the pipeline.
             The decode unit issues two instructions in parallel to the execution unit, unless it
       encounters an issue restriction. Table 14.3 shows the most common restriction cases.

       Integer Execute Unit
       The instruction execute unit consists of two symmetric arithmetic logic unit (ALU)
       pipelines, an address generator for load and store instructions, and the multiply

       3
        See Appendix I for a discussion of scoreboarding.
```


## PDF page 572

```text
Table 14.2 Cortex-A8 Memory System Effects on Instruction Timings

  Replay Event                   Delay                                    Description

 Load data miss            8 cycles                1. A load instruction misses in the L1 data cache.
                                                   2. A request is then made to the L2 data cache.
                                                   3. If a miss also occurs in the L2 data cache, then a sec-
                                                      ond replay occurs. The number of stall cycles depends
                                                      on the external system memory timing. The minimum
                                                      time required to receive the critical word for an L2
                                                      cache miss is approximately 25 cycles, but can be
                                                      much longer because of L3 memory latencies.
 Data TLB miss             24 cycles               1. A table walk because of a miss in the L1 TLB causes
                                                      a 24-cycle delay, assuming the translation table
                                                      entries are found in the L2 cache.
                                                   2. If the translation table entries are not present in the
                                                      L2 cache, the number of stall cycles depends on the
                                                      external system memory timing.
 Store buffer full         8 cycles plus latency   1. A store instruction miss does not result in any stalls
                           to drain fill buffer       unless the store buffer is full.
                                                   2. In the case of a full store buffer, the delay is at least
                                                      eight cycles. The delay can be more if it takes longer
                                                      to drain some entries from the store buffer.
 Unaligned load or         8 cycles                1. If a load instruction address is unaligned and the full
 store request                                        access is not contained within a 128-bit boundary,
                                                      there is a 8-cycle penalty.
                                                   2. If a store instruction address is unaligned and the full
                                                      access is not contained within a 64-bit boundary,
                                                      there is a 8-cycle penalty.



          pipeline. The execute pipelines also perform register write back. The instruction
          execute unit:
              • Executes all integer ALU and multiply operations, including flag generation
              • Generates the virtual addresses for loads and stores and the base write-back
                value, when required
              • Supplies formatted data for stores and forwards data and flags
              • Processes branches and other changes of instruction stream and evaluates in-
                struction condition codes
               For ALU instructions, either pipeline can be used, consisting of the following
          stages:
                  E0 Access register file. Up to six registers can be read from the register file for
                  two instructions.
                  E1 The barrel shifter (Figure 12.25) performs its function, if needed.
                  E2 The ALU unit (Figure 12.25) performs its function.
                  E3 If needed, this stage completes saturation arithmetic used by some ARM
                  data processing instructions.
```


## PDF page 573

```text
Table 14.3 Cortex-A8 Dual-Issue Restrictions
 ^




 Restriction
   Type                      Description               Example          Cycle             Restriction

 Load/store       There is only one LS pipeline.      LDR r5, [r6]        1
 resource         Only one LS instruction can         STR r7, [r8]        2     Wait for LS unit
 hazard           be issued per cycle. It can be in   MOV r9, r10         2     Dual issue possible
                  pipeline 0 or pipeline 1
 Multiply         There is only one multiply          ADD r1, r2, r3      1
 resource         pipeline, and it is only            MUL r4, r5, r6      2     Wait for pipeline 0
 hazard           available in pipeline 0.            MUL r7, r8, r9      3     Wait for multiply unit
 Branch           There can be only one               BX r1               1
 resource         branch per cycle. It can be in      BEQ 0x1000          2     Wait for branch Dual
 hazard           pipeline 0 or pipeline 1. A         ADD r1, r2, r3      2     issue possible
                  branch is any instruction that
                  changes the PC.
 Data output      Instructions with the same          MOVEQ r1, r2        1
 hazard           destination cannot be issued in     MOVNE r1, r3        2     Wait because of output
                  the same cycle. This can happen                               dependency
                  with conditional code.              LDR r5, [r6]        2     Dual issue possible
 Data             Instructions cannot be issued       ADD r1, r2, r3      1
 source           if their data is not available.     ADD r4, r1, r6      2     Wait for r1
 hazard           See the scheduling tables for       LDR r7, [r4]        4     Wait two cycles for r4
                  source requirements and
                  stages results.
 Multi-cycle      Multi-cycle instructions must       MOV r1, r2          1     Wait for pipeline 0, transfer r4
 instructions     issue in pipeline 0 and can         LDM r3, {r4-r7}     2     Transfer r5, r6
                  only dual issue in their last       LDM (cycle 2)       3     Transfer r7
                  iteration.                          LDM (cycle 3)       4     Dual issue possible on last
                                                                                  transfer
                                                      ADD r8, r9, r10     4



                 E4 Any change in control flow, including branch misprediction, exceptions,
                 and memory system replays are prioritized and processed.
                 E5 Results of ARM instructions are written back into the register file.
                  Instructions that invoke the multiply unit (Figure 12.25) are routed to pipe0; the
            multiply operation is performed in stages E1 through E3, and the multiply accumulate
            operation in stage E4.
                  The load/store pipeline runs parallel to the integer pipeline. The stages are as
            follows:
                 E1 The memory address is generated from the base and index register.
                 E2 The address is applied to the cache arrays.
                 E3 In the case of a load, data are returned and formatted for forwarding to
                 the ALU or MUL unit. In the case of a store, the data are formatted and ready
                 to be written into the cache.
                 E4 Performs updates to the L2 cache, if required.
                 E5 Results of ARM instructions are written back into the register file.
```


## PDF page 574

```text
                                                                 14.4 /ARM CORTEX-A8                   551
Table 14.4 Cortex-A8 Example Dual Issue Instruction Sequence for Integer Pipeline

 Cycle     Program Counter             Instruction                  Timing Description

   1           0x00000ed0       BX r14                    Dual issue pipeline 0
   1           0x00000ee4       CMP r0,#0                 Dual issue in pipeline 1
   2           0x00000ee8       MOV r3,#3                 Dual issue pipeline 0
   2           0x00000eec       MOV r0,#0                 Dual issue in pipeline 1
   3           0x00000ef0       STREQ r3,[r1,#0]          Dual issue in pipeline 0, r3 not needed
                                                          until E3
   3           0x00000ef4       CMP r2,#4                 Dual issue in pipeline 1
   4           0x00000ef8       LDRLS pc,[pc,r2,LSL #2]   Single issue pipeline 0, 1 cycle for
                                                          load to pc, no extra cycle for shift since
                                                          LSL #2
   5           0x00000f2c       MOV r0,#1                 Dual issue with 2nd iteration of load in
                                                          pipeline 1
   6           0x00000f30       B {pc} + 8                #0xf38 dual issue pipeline 0
   7           0x00000f38       STR r0,[r1,#0]            Dual issue pipeline 1
   7           0x00000f3c:      LDR pc,[r13],#4           Single issue pipeline 0, 1 cycle for load
                                                          to pc
   8           0x0000017c       ADD r2,r4,#0xc            Dual issue with 2nd iteration of load in
                                                          pipeline 1
   9           0x00000180       LDR r0,[r6,#4]            Dual issue pipeline 0
   9           0x00000184       MOV r1,#0xa               Dual issue pipeline 1
   12          0x00000188       LDR r0,[r0,#0]            Single issue pipeline 0: r0 produced in
                                                          E3, required in E1, so 2 cycle stall
   13          0x0000018c       STR r0,[r4,#0]            Single issue pipeline 0 due to LS resource
                                                          hazard, no extra delay for r0 since
                                                          produced in E3 and consumed in E3
   14          0x00000190       LDR r0,[r4,#0xc]          Single issue pipeline 0 due to LS resource
                                                          hazard
   15          0x00000194       LDMFD r13!,{r4-r6,r14}    Load multiple loads r4 in 1st cycle, r5 and
                                                          r6 in 2nd cycle, r14 in 3rd cycle, 3 cycles
                                                          total
   17          0x00000198       B {pc}0xda8              #0xf40 dual issue in pipeline 1 with 3rd
                                                          cycle of LDM
   18          0x00000f40       ADD r0,r0,#2 ARM          Single issue in pipeline 0
   19          0x00000f44       ADD r0,r1,r0 ARM          Single issue in pipeline 0, no dual issue
                                                          due to hazard on r0 produced in E2 and
                                                          required in E2



              Table 14.4 shows a sample code segment and indicates how the processor
         might schedule it.

         SIMD and Floating-Point Pipeline
         All SIMD and floating-point instructions pass through the integer pipeline and
         are processed in a separate 10-stage pipeline (Figure 14.12). This unit, referred to
```


## PDF page 575

```text
                                                        NEON register writeback



                                              DUP        MUL       MUL       ACC       ACC    WB
                                                          1         2         1         2                Integer
                                                                                                          ALU,
              Instruction decode                                                                          MAC,
                                              Shift 1    Shift 2   Shift 3                    WB
                                                                                                         SHIFT
 16-entry       Dec       Score-    REg
                                                                                                           pipes
   Inst        queue      board     read
  queue                               +       FMT        ALU       ABS                        WB
                 +           +
    +          Rd/Wr       Issue     M3
   Inst        check       logic   fwding
                                                        FMUL       FMUL      FMUL      FMUL           Non-IEEE
   Dec                             muxes      FDUP                                            WB
                                                          1          2         3         4           FMUL pipe

                                                        FADD       FADD      FADD      FADD           Non-IEEE
                                              FFMT        1          2         3         4    WB
                                                                                                     FADD pipe

                                                                                                            IEEE
               Load and store                 VFP         WB                                        single/double
               with alignment                                                                      precision VFP
                                                                                                      Load/store
 Mux L1/       8-entry     Load    Mux        PERM      PERM       Store     8-entry
                store              with                                       store           WB            and
  MCR           queue      Align   NRF          1         2        Align      queue                     permute

Figure 14.12 ARM Cortex-A8 NEON and Floating-Point Pipeline




            as the NEON unit, handles packed SIMD instructions, and provides two types of
            floating-point support. If implemented, a vector floating-point (VFP) coprocessor
            performs floating-point operations in compliance with IEEE 754. If the coproces-
            sor is not present, then separate multiply and add pipelines implement the floating-
            point operations



  14.5 RECOMMENDED READING

            Two good book-length treatments of superscalar design are [SHEN05] and [OMON99].
            Worthwhile survey articles on the subject are [SMIT95] and [SIMA97]. [JOUP89a] examines
            instruction-level parallelism, looks at various techniques for maximizing parallelism, and
            compares superscalar and superpipelined approaches using simulation. Recent papers that
            provide good coverage of superscalar design issues include [SIMA04], [PATT01], and
            [MOSH01].
                  [POPE91] provides a detailed look at a proposed superscalar machine. It also provides
            an excellent tutorial on the design issues related to out-of-order instruction policies. Another
            look at a proposed system is found in [KUGA91]; this article raises and considers most of the
            important design issues for superscalar implementation. [LEE91] examines software tech-
            niques that can be used to enhance superscalar performance. [WALL91] is an interesting
            study of the extent to which instruction-level parallelism can be exploited in a superscalar
            processor.
```


## PDF page 576

```text
       Volume I of [INTE04a] provides general description of the Pentium 4 pipeline; more
detail is provided in [INTE01a] and [INTE01b]. Another detailed treatment is [FOG08b].
       [JOHN08] and [ARM08a] provide thorough coverage of the ARM Cortex-A8
pipeline. [RICH07] is a good overview.


 ARM08a ARM Limited. Cortex-A8 Technical Reference Manual. ARM DDI 0344E,
     2008. www.arm.com
 FOG08b Fog, A. The Microarchitecture of Intel and AMD CPUs. Copenhagen University
     College of Engineering, 2008. http://www.agner.org/optimize/
 HINT01 Hinton, G., et al. “The Microarchitecture of the Pentium 4 Processor.” Intel
     Technology Journal, Q1 2001. http://developer.intel.com/technology/itj/
 INTE01a Intel Corp. Intel Pentium 4 Processor Optimization Reference Manual. Docu-
     ment 248966-04 2001. http://developer.intel.com/design/Pentium4/documentation.
     htm.
 INTE01b Intel Corp. Desktop Performance and Optimization for Intel Pentium 4
     Processor. Document 248966-04 2001. http://developer.intel.com/design/Pentium4/
     documentation.htm.
 INTE04a Intel Corp. IA-32 Intel Architecture Software Developer’s Manual (4 volumes).
     Document 253665 through 253668. 2004. http://developer.intel.com/design/Pentium4/
     documentation.htm.
 JOHN08 John, E., and Rubio, J. Unique Chips and Systems. Boca Raton, FL: CRC
     Press, 2008.
 JOUP89a Jouppi, N., and Wall, D. “Available Instruction-Level Parallelism for Superscalar
     and Superpipelined Machines.” Proceedings, Third International Conference on
     Architectural Support for Programming Languages and Operating Systems, April 1989.
 KUGA91 Kuga, M.; Murakami, K.; and Tomita, S. “DSNS (Dynamically-hazard
     resolved, Statically-code-scheduled, Nonuniform Superscalar): Yet Another Super-
     scalar Processor Architecture.” Computer Architecture News, June 1991.
 LEE91 Lee, R.; Kwok,A.; and Briggs, F.“The Floating Point Performance of a Superscalar
     SPARC Processor.” Proceedings, Fourth International Conference on Architectural
     Support for Programming Languages and Operating Systems, April 1991.
 MOSH01 Moshovos, A., and Sohi, G. “Microarchitectural Innovations: Boosting Micro-
     processor Performance Beyond Semiconductor Technology Scaling.” Proceedings
     of the IEEE, November 2001.
 OMON99 Omondi, A. The Microarchitecture of Pipelined and Superscalar Computers.
     Boston: Kluwer, 1999.
 PATT01 Patt, Y. “Requirements, Bottlenecks, and Good Fortune: Agents for Micro-
     processor Evolution.” Proceedings of the IEEE, November 2001.
 POPE91 Popescu, V., et al. “The Metaflow Architecture.” IEEE Micro, June 1991.
 RICH07 Riches, S., et al. “A Fully Automated High Performance Implementation of
     ARM Cortex-A8.” IQ Online, Vol. 6, No. 3, 2007. www.arm.com/iqonline
 SHEN05 Shen, J., and Lipasti, M. Modern Processor Design: Fundamentals of Superscalar
     Processors. New York: McGraw-Hill, 2005.
 SIMA97 Sima, D. “Superscalar Instruction Issue.” IEEE Micro, September/October 1997.
 SIMA04 Sima, D. “Decisive Aspects in the Evolution of Microprocessors.” Proceedings
     of the IEEE, December 2004.
```


## PDF page 577

```text
          SMIT95 Smith, J., and Sohi, G. “The Microarchitecture of Superscalar Processors.”
              Proceedings of the IEEE, December 1995.
          WALL91 Wall, D. “Limits of Instruction-Level Parallelism.” Proceedings, Fourth Inter-
              national Conference on Architectural Support for Programming Languages and
              Operating Systems, April 1991.




 14.6 KEY TERMS, REVIEW QUESTIONS, AND PROBLEMS

Key Terms

 antidependency                    machine parallelism                register renaming
 branch prediction                 micro-operations                   resource conflict
 commit                            micro-ops                          retire
 flow dependency                   out-of-order                       superpipelined
 in-order issue                       completion                      superscalar
 in-order completion               out-of-order issue                 true data dependency
 instruction issue                 output dependency                  write-read dependency
 instruction-level parallelism     procedural dependency              write-write
 instruction window                read-write dependency                 dependency


        Review Questions
         14.1   What is the essential characteristic of the superscalar approach to processor design?
         14.2   What is the difference between the superscalar and superpipelined approaches?
         14.3   What is instruction-level parallelism?
         14.4   Briefly define the following terms:
                 • True data dependency
                 • Procedural dependency
                 • Resource conflicts
                 • Output dependency
                 • Antidependency
         14.5   What is the distinction between instruction-level parallelism and machine parallelism?
         14.6   List and briefly define three types of superscalar instruction issue policies.
         14.7   What is the purpose of an instruction window?
         14.8   What is register renaming and what is its purpose?
         14.9   What are the key elements of a superscalar processor organization?


        Problems
         14.1   When out-of-order completion is used in a superscalar processor, resumption of exe-
                cution after interrupt processing is complicated, because the exceptional condition
                may have been detected as an instruction that produced its result out of order. The
                program cannot be restarted at the instruction following the exceptional instruction,
                because subsequent instructions have already completed, and doing so would cause
                these instructions to be executed twice. Suggest a mechanism or mechanisms for deal-
                ing with this situation.
```


## PDF page 578

```text
14.2   Consider the following sequence of instructions, where the syntax consists of an op-
       code followed by the destination register followed by one or two source registers:
                   0          ADD       R3, R1, R2
                   1          LOAD      R6, [R3]
                   2          AND       R7, R5, 3
                   3          ADD       R1, R6, R0
                   4          SRL       R7, R0, 8
                   5          OR        R2, R4, R7
                   6          SUB       R5, R3, R4
                   7          ADD       R0, R1, R10
                   8          LOAD      R6, [R5]
                   9          SUB       R2, R1, R6
                  10          AND       R3, R7, 15

       Assume the use of a four-stage pipeline: fetch, decode/issue, execute, write back. As-
       sume that all pipeline stages take one clock cycle except for the execute stage. For
       simple integer arithmetic and logical instructions, the execute stage takes one cycle,
       but for a LOAD from memory, five cycles are consumed in the execute stage.
             If we have a simple scalar pipeline but allow out-of-order execution, we can
       construct the following table for the execution of the first seven instructions:

                     Instruction     Fetch      Decode       Execute      Write Back

                          0            0           1            2              3
                          1            1           2            4              9
                          2            2           3            5              6
                          3            3           4           10             11
                          4            4           5            6              7
                          5            5           6            8             10
                          6            6           7            9             12


       The entries under the four pipeline stages indicate the clock cycle at which each instruc-
       tion begins each phase. In this program, the second ADD instruction (instruction 3) de-
       pends on the LOAD instruction (instruction 1) for one of its operands, r6. Because the
       LOAD instruction takes five clock cycles, and the issue logic encounters the dependent
       ADD instruction after two clocks, the issue logic must delay the ADD instruction for
       three clock cycles. With an out-of-order capability, the processor can stall instruction 3 at
       clock cycle 4, and then move on to issue the following three independent instructions,
       which enter execution at clocks 6, 8, and 9. The LOAD finishes execution at clock 9, and
       so the dependent ADD can be launched into execution on clock 10.
       a. Complete the preceding table.
       b. Redo the table assuming no out-of-order capability. What is the savings using the
           capability?
       c. Redo the table assuming a superscalar implementation that can handle two in-
           structions at a time at each stage.
14.3   Consider the following assembly language program:
                  I1: Move R3, R7                   /R3 ← (R7)/
                  I2: Load R8, (R3)                 /R8 ← Memory (R3)/
                  I3: Add R3, R3, 4                 /R3 ← (R3) + 4/
                  I4: Load R9, (R3)                 /R9 ← Memory (R3)/
                  I5: BLE R8, R9, L3                /Branch if (R9) > (R8)/
       This program includes WAW, RAW, and WAR dependencies. Show these.
```


## PDF page 579

```text
                       Decode                   Execute                    Write        Cycle
                      I1     I2                                                          1
                              I2                          I1                             2
                              I2                          I1                             3
                      I3      I4                  I2                                     4
                      I5      I6                  I4      I3          I1           I2    5
                      I5      I6           I5             I3                             6
                                           I5     I6                  I3           I4    7
                                                                                         8
                                                                      I5           I6    9

                   Figure 14.13 An In-Order Issue, In-Order-Completion Execution
                   Sequence



        14.4   a. Identify the write-read, write-write, and read-write dependencies in the following
                   instruction sequence:
                           I1: R1 = 100
                           I2: R1 = R2 + R4
                           I3: R2 = r4 – 25
                           I4: R4 = R1 + R3
                           I5: R1 = R1 + 30
               b. Rename the registers from part (a) to prevent dependency problems. Identify ref-
                   erences to initial register values using the subscript “a” to the register reference.
        14.5   Consider the “in-order-issue/in-order-completion” execution sequence shown in
               Figure 14.13.
               a. Identify the most likely reason why I2 could not enter the execute stage until the
                   fourth cycle. Will “in-order issue/out-of-order completion” or “out-of-order issue/
                   out-of-order completion” fix this? If so, which?
               b. Identify the reason why I6 could not enter the write stage until the nineth cycle.
                   Will “in-order issue/out-of-order completion” or “out-of-order issue/out-of-order
                   completion” fix this? If so, which?
        14.6   Figure 14.14 shows an example of a superscalar processor organization. The processor
               can issue two instructions per cycle if there is no resource conflict and no data depen-
               dence problem. There are essentially two pipelines, with four processing stages (fetch,
               decode, execute, and store). Each pipeline has its own fetch decode and store unit.
               Four functional units (multiplier, adder, logic unit, and load unit) are available for use
               in the execute stage and are shared by the two pipelines on a dynamic basis. The two
               store units can be dynamically used by the two pipelines, depending on availability at
               a particular cycle. There is a lookahead window with its own fetch and decoding logic.
               This window is used for instruction lookahead for out-of-order instruction issue.
                      Consider the following program to be executed on this processor:
                           I1: Load R1, A              /R1 ← Memory (A)/
                           I2: Add R2, R1              /R2 ← (R2) + R(1)/
                           I3: Add R3, R4              /R3 ← (R3) + R(4)/
                           I4: Mul R4, R5              /R4 ← (R4) + R(5)/
                           I5: Comp R6                 /R6 ← (R6)/
                           I6: Mul R6, R7              /R3 ← (R3) + R(4)/
               a. What dependencies exist in the program?
               b. Show the pipeline activity for this program on the processor of Figure 14.14 using
                   in-order issue with in-order completion policies and using a presentation similar
                   to Figure 14.2.
```


## PDF page 580

```text
                    Fetch      Decode                 Execute stage         Store
                    stage       stage                                      (write
                                                       Multiplier
                                                                            back)
                                                      m1 m2 m3
                       f1         d1                     Adder                s1
                                                         a1 a2
                       f2         d2                      Logic
                                                           e1
                       f3         d3                      Load                s2
                      Lookahead window
                                                           e2


              Figure 14.14   A Dual-Pipeline Superscalar Processor


              c. Repeat for in-order issue with out-of-order completion.
              d. Repeat for out-of-order issue with out-of-order completion.
       14.7   Figure 14.15 is from a paper on superscalar design. Explain the three parts of the fig-
              ure, and define w, x, y, and z.
       14.8   Yeh’s dynamic branch prediction algorithm, used on the Pentium 4, is a two-level
              branch prediction algorithm. The first level is the history of the last n branches. The
              second level is the branch behavior of the last s occurrences of that unique pattern of
              the last n branches. For each conditional branch instruction in a program, there is an
              entry in a Branch History Table (BHT). Each entry consists of n bits corresponding to
              the last n executions of the branch instruction, with a 1 if the branch was taken and a



From w                                   To x, y, z                                          To x
                     (a)
                                                         From w                              To y

                                                                                             To z
                                                                            (b)
                                         To x

                                         To y

From w

                                         To z


                     (c)
Figure 14.15 Figure for Problem 14.7
```


## PDF page 581

```text
 T                                T              N                             T                  N
          1/T                           3/ T                 2/ T                      3/ T                 2/ T
                                                                                                  T
                                                N
                                                                                              T
      T         N                       T                       N                                       N
                                                         T
                                                                                                  N
          0/N                           1/ T                 0/ N                      1/ N                 0/ N
                                                     T                                            T
                    N                                               N                                              N

          (a)                                     (b)                                             (c)


            T                   N                              T             N
                    3/T                 2/ T                        3/ T               2/ T
                                 T                                            T

                    T                       N                       T              N

                                N                                            N
                    1/N                 0/ N                        1/ N               0/ N
                                 T                                            T
                                                N                                             N

                                (d)                                         (e)

 Figure 14.16 Figure for Problem 14.8


                        0 if the branch was not. Each BHT entry indexes into a Pattern Table (PT) that has 2n
                        entries, one for each possible pattern of n bits. Each PT entry consists of s bits that are
                        used in branch prediction, as was described in Chapter 12 (e.g., Figure 12.19). When a
                        conditional branch is encountered during instruction fetch and decode, the address of
                        the instruction is used to retrieve the appropriate BHT entry, which shows the recent
                        history of the instruction. Then, the BHT entry is used to retrieve the appropriate PT
                        entry for branch prediction. After the branch is executed, the BHT entry is updated,
                        and then the appropriate PT entry is updated.
                        a. In testing the performance of this scheme, Yeh tried five different prediction
                             schemes, illustrated in Figure 14.16. Identify which three of these schemes corre-
                             spond to those shown in Figures 12.19 and 12.28. Describe the remaining two
                             schemes.
                        b. With this algorithm, the prediction is not based on just the recent history of this
                             particular branch instruction. Rather, it is based on the recent history of all pat-
                             terns of branches that match the n-bit pattern in the BHT entry for this instruc-
                             tion. Suggest a rationale for such a strategy.
```
