# Parallel Organization

Source: William Stallings, Computer Organization and Architecture, 8th edition (2010).


## PDF page 650

```text
       PART FIVE

       Parallel Organization

P.1 ISSUES FOR PART FIVE

   The final part of the book looks at the increasingly important area of parallel orga-
   nization. In a parallel organization, multiple processing units cooperate to execute
   applications. Whereas a superscalar processor exploits opportunities for parallel ex-
   ecution at the instruction level, a parallel processing organization looks for a grosser
   level of parallelism, one that enables work to be done in parallel, and cooperatively,
   by multiple processors. A number of issues are raised by such organizations. For ex-
   ample, if multiple processors, each with its own cache, share access to the same
   memory, hardware or software mechanisms must be employed to ensure that both
   processors share a valid image of main memory; this is known as the cache coher-
   ence problem. This design issue, and others, is explored in Part Five.


    ROAD MAP FOR PART FIVE

          Chapter 17 Parallel Processing
          Chapter 17 provides an overview of parallel processing considerations. Then
          the chapter looks at three approaches to organizing multiple processors: sym-
          metric multiprocessors (SMPs), clusters, and nonuniform memory access
          (NUMA) machines. SMPs and clusters are the two most common ways of
          organizing multiple processors to improve performance and availability.
          NUMA systems are a more recent concept that have not yet achieved wide-
          spread commercial success but that show considerable promise. Finally,
          Chapter 17 looks at the specialized organization known as a vector processor.
          Chapter 18 Multicore Computers
          A multicore computer is a computer chip that contains more than one
          processor (core). Multicore chips allow for greater increases in computing
          power in contrast to a single power continually made to run faster. Chapter
          18 looks at some of the fundamental design issues for multicore computers
          and provides examples from the Intel x86 and ARM architectures.

                                                                                      627
```
