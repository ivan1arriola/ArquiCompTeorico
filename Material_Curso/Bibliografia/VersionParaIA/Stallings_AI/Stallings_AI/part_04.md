# The Control Unit

Source: William Stallings, Computer Organization and Architecture, 8th edition (2010).


## PDF page 582

```text
       PART FOUR

       The Control Unit

P.1 ISSUES FOR PART FOUR

   In Part Three, we focused on machine instructions and the operations performed
   by the processor to execute each instruction. What was left out of this discussion is
   exactly how each individual operation is caused to happen. This is the job of the
   control unit.
      The control unit is that portion of the processor that actually causes things to
   happen. The control unit issues control signals external to the processor to cause
   data exchange with memory and I/O modules. The control unit also issues control
   signals internal to the processor to move data between registers, to cause the ALU
   to perform a specified function, and to regulate other internal operations. Input to
   the control unit consists of the instruction register, flags, and control signals from
   external sources (e.g., interrupt signals).


    ROAD MAP FOR PART FOUR

          Chapter 15 Control Unit Operation
          In Chapter 15, we turn to a discussion of how processor functions are per-
          formed or, more specifically, how the various elements of the processor are
          controlled to provide these functions, by means of the control unit. It is shown
          that each instruction cycle is made up of a set of micro-operations that gener-
          ate control signals. Execution is accomplished by the effect of these control
          signals, emanating from the control unit to the ALU, registers, and system
          interconnection structure. Finally, an approach to the implementation of the
          control unit, referred to as hardwired implementation, is presented.

          Chapter 16 Microprogrammed Control
          In Chapter 16, we see how the concept of micro-operation leads to an
          elegant and powerful approach to control unit implementation, known as
          microprogramming. In essence, a lower-level programming language is


                                                                                        559
```


## PDF page 583

```text
      developed. Each instruction in the machine language of the processor is
      translated into a sequence of lower-level control unit instructions. These
      lower-level instructions are referred to as microinstructions, and the
      process of translation is referred to as microprogramming. The chapter
      describes the layout of a control memory containing a microprogram for
      each machine instruction is described. The structure and function of the
      microprogrammed control unit can then be explained.




560
```
