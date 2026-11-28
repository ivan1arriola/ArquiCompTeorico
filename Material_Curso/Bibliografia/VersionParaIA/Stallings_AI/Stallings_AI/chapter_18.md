# Multicore Computers

Source: William Stallings, Computer Organization and Architecture, 8th edition (2010).


## PDF page 707

```text
                                              CHAPTER

MULTICORE COMPUTERS
      18.1 Hardware Performance Issues
                 Increase in Parallelism
                 Power Consumption
      18.2 Software Performance Issues
                 Software on Multicore
                 Application Example: Valve Game Software
      18.3 Multicore Organization
      18.4 Intel x86 Multicore Organization
                 Intel Core Duo
                 Intel Core i7
      18.5 ARM11 MPCore
                 Interrupt Handling
                 Cache Coherency
      18.6 Recommended Reading and Web Site
      18.7 Key Terms, Review Questions, and Problems




684
```


## PDF page 708

```text
                                  KEY POINTS
    ◆ A multicore computer, or chip multiprocessor, combines two or more proces-
      sors on a single computer chip.
    ◆ The use of ever more complex single-processor chips has reached a limit
      due to hardware performance issues, including limits in instruction-level
      parallelism and power limitations.
    ◆ On the other hand, the multicore architecture poses challenges to software
      developers to exploit the capability for multithreading across multiple cores.
    ◆ The main variables in a multicore organization are the number of proces-
      sors on the chip, the number of levels of cache memory, and the extent to
      which cache memory is shared.
    ◆ Another organizational design decision in a multicore system is whether
      the individual cores will be superscalar or will implement simultaneous
      multithreading (SMT).



   A multicore computer, also known as a chip multiprocessor, combines two or more
   processors (called cores) on a single piece of silicon (called a die). Typically, each
   core consists of all of the components of an independent processor, such as registers,
   ALU, pipeline hardware, and control unit, plus L1 instruction and data caches. In
   addition to the multiple cores, contemporary multicore chips also include L2 cache
   and, in some cases, L3 cache.
          This chapter provides an overview of multicore systems. When begin with a look
   at the hardware performance factors that led to the development of multicore comput-
   ers and the software challenges of exploiting the power of a multicore system. Next, we
   look at multicore organization. Finally, we examine two examples of multicore prod-
   ucts, those of Intel and ARM.


18.1 HARDWARE PERFORMANCE ISSUES

   As we discuss in Chapter 2, microprocessor systems have experienced a steady, ex-
   ponential increase in execution performance for decades. Figure 2.12 shows that this
   increase is due partly to refinements in the organization of the processor on the
   chip, and partly to the increase in the clock frequency.

   Increase in Parallelism
   The organizational changes in processor design have primarily been focused on in-
   creasing instruction-level parallelism, so that more work could be done in each
   clock cycle. These changes include, in chronological order (Figure 18.1):
      • Pipelining: Individual instructions are executed through a pipeline of stages so
        that while one instruction is executing in one stage of the pipeline, another in-
        struction is executing in another stage of the pipeline.
```


## PDF page 709

```text
                                                              Issue logic
                                      Program counter                  Single-thread register file
                                    Instruction fetch unit            Execution units and queues

                                     L1 instruction cache                          L1 data cache

                                                               L2 cache

                                                         (a) Superscalar


                                                              Issue logic




                                                                                                                Registers n
                                                                      Regoster 1
                                                               PC n
                        PC 1




                                    Instruction fetch unit              Execution units and queues

                                     L1 instruction cache                          L1 data cache

                                                               L2 cache

                                                (b) Simultaneous multithreading
                        (superscalar or SMT)




                                                                                                   (superscalar or SMT)
                                                                                                          CPU n
                               CPU 1
                         L1-D




                                                                                                   L1-D
                         L1-I




                                                                                                   L1-I




                                                               L2 cache

                                                             (c) Multicore

                     Figure 18.1 Alternative Chip Organizations




          • Superscalar: Multiple pipelines are constructed by replicating execution re-
            sources. This enables parallel execution of instructions in parallel pipelines, so
            long as hazards are avoided.
          • Simultaneous multithreading (SMT): Register banks are replicated so that
            multiple threads can share the use of pipeline resources.
             For each of these innovations, designers have over the years attempted to in-
       crease the performance of the system by adding complexity. In the case of pipelin-
       ing, simple three-stage pipelines were replaced by pipelines with five stages, and
```


## PDF page 710

```text
then many more stages, with some implementations having over a dozen stages.
There is a practical limit to how far this trend can be taken, because with more
stages, there is the need for more logic, more interconnections, and more control sig-
nals. With superscalar organization, performance increases can be achieved by in-
creasing the number of parallel pipelines. Again, there are diminishing returns as
the number of pipelines increases. More logic is required to manage hazards and to
stage instruction resources. Eventually, a single thread of execution reaches the
point where hazards and resource dependencies prevent the full use of the multiple
pipelines available. This same point of diminishing returns is reached with SMT, as
the complexity of managing multiple threads over a set of pipelines limits the num-
ber of threads and number of pipelines that can be effectively utilized.
      Figure 18.2, from [OLUK05], is instructive in this context. The upper graph
shows the exponential increase in Intel processor performance over the years.1
The middle graph is calculated by combining Intel’s published SPEC CPU figures
and processor clock frequencies to give a measure of the extent to which perfor-
mance improvement is due to increased exploitation of instruction-level paral-
lelism. There is a flat region in the late 1980s before parallelism was exploited
extensively. This is followed by a steep rise as designers were able to increasingly
exploit pipelining, superscalar techniques, and SMT. But, beginning about 2000, a
new flat region of the curve appears, as the limits of effective exploitation of
instruction-level parallelism are reached.
      There is a related set of problems dealing with the design and fabrication of
the computer chip. The increase in complexity to deal with all of the logical issues
related to very long pipelines, multiple superscalar pipelines, and multiple SMT
register banks means that increasing amounts of the chip area is occupied with co-
ordinating and signal transfer logic. This increases the difficulty of designing, fabri-
cating, and debugging the chips. The increasingly difficult engineering challenge
related to processor logic is one of the reasons that an increasing fraction of the
processor chip is devoted to the simpler memory logic. Power issues, discussed
next, provide another reason.


Power Consumption
To maintain the trend of higher performance as the number of transistors per chip
rise, designers have resorted to more elaborate processor designs (pipelining, super-
scalar, SMT) and to high clock frequencies. Unfortunately, power requirements
have grown exponentially as chip density and clock frequency have risen. This is
shown in the lowest graph in Figure 18.2.
       One way to control power density is to use more of the chip area for cache
memory. Memory transistors are smaller and have a power density an order of mag-
nitude lower than that of logic (see Figure 18.3a). As Figure 18.3b, from [BORK03],
shows, the percentage of the chip area devoted to memory has grown to exceed 50%
as the chip transistor density has increased.


1
 The data are based on published SPEC CPU figures from Intel, normalized across varying suites.
```


## PDF page 711

```text
                                      10,000



         Relative performance          1000


                                        100


                                         10


                                          1


                                         0.1
                                               1985   1987   1989   1991   1993   1995   1997   1999   2001   2003



                                        0.45

                                        0.40
         Relative performance/cycle




                                        0.35
                                        0.30

                                        0.25

                                        0.20

                                        0.15

                                        0.10

                                        0.05
                                          0
                                               1985   1987   1989   1991   1993   1995   1997   1999   2001   2003



                                        100
         Power (watts)




                                         10




                                          0
                                               1985   1987   1989   1991   1993   1995   1997   1999   2001   2003

         Figure 18.2 Some Intel Hardware Trends
```


## PDF page 712

```text
Power density                                                        Cache percent
 (watts/cm2)                                                        of full chip area
 100                                                                 100

                  Logic
                                                                       80


                                                                       60
  10
                                                                       40
              Memory

                                                                       20


   1                                                                    1
       0.25                    0.18       0.13            0.10              0.7            0.35          0.18   0.1
                             Feature size (μm)                                           Feature size (μm)
                             (a) Power density                                             (b) Chip area
Figure 18.3 Power and Memory Considerations



       Figure 18.4, from [BORK07], shows where the power consumption trend is
leading. By 2015, we can expect to see microprocessor chips with about 100 billion
transistors on a 300 mm2 die. Assuming about 50–60% of the chip area is devoted to
memory, the chip will support cache memory of about 100 MB and leave over 1 bil-
lion transistors available for logic.
       How to use all those logic transistors is a key design issue. As discussed ear-
lier in this section, there are limits to the effective use of such techniques as su-
perscalar and SMT. In general terms, the experience of recent decades has been



                            1012


                            1011


                            1010
              Transistors




                                               Total
                            109             transistors


                            108
                                               Logic
                                            transistors
                            107


                            106
                                   2001   2003    2005       2007    2009         2011   2013     2015   2017
              Figure 18.4 Chip Utilization of Transistors
```


## PDF page 713

```text
       encapsulated in a rule of thumb known as Pollack’s rule [POLL99], which states
       that performance increase is roughly proportional to square root of increase in
       complexity. In other words, if you double the logic in a processor core, then it deliv-
       ers only 40% more performance. In principle, the use of multiple cores has the po-
       tential to provide near-linear performance improvement with the increase in the
       number of cores.
             Power considerations provide another motive for moving toward a multi-
       core organization. Because the chip has such a huge amount of cache memory, it
       becomes unlikely that any one thread of execution can effectively use all that
       memory. Even with SMT, you are multithreading in a relatively limited fashion
       and cannot therefore fully exploit a gigantic cache, whereas a number of rela-
       tively independent threads or processes has a greater opportunity to take full ad-
       vantage of the cache memory.


 18.2 SOFTWARE PERFORMANCE ISSUES

       A detailed examination of the software performance issues related to multicore or-
       ganization is beyond our scope. In this section, we first provide an overview of these
       issues, and then look at an example of an application designed to exploit multicore
       capabilities.

       Software on Multicore
       The potential performance benefits of a multicore organization depend on the abil-
       ity to effectively exploit the parallel resources available to the application. Let us
       focus first on a single application running on a multicore system. Recall from
       Chapter 2 that Amdahl’s law states that:
                               time to execute program on a single processor
                 Speedup =
                             time to execute program on N parallel processors
                                   1
                           =                                                           (18.1)
                                         f
                             (1 - f) +
                                        N
       The law assumes a program in which a fraction (1 - f) of the execution time in-
       volves code that is inherently serial and a fraction f that involves code that is infi-
       nitely parallelizable with no scheduling overhead.
              This law appears to make the prospect of a multicore organization attractive.
       But as Figure 18.5a shows, even a small amount of serial code has a noticeable im-
       pact. If only 10% of the code is inherently serial (f = 0.9), the running the program
       on a multicore system with 8 processors yields a performance gain of only a factor of
       4.7. In addition, software typically incurs overhead as a result of communication and
       distribution of work to multiple processors and cache coherence overhead. This re-
       sults in a curve where performance peaks than then begins to degrade because of
       the increased burden of the overhead of using multiple processors. Figure 18.5b,
       from [MCDO05], is a representative example.
```


## PDF page 714

```text
                                                                                           0%
                                8

                                                                                                 2%

                                6
                                                                                               5%


            Relative speedup                                                                     10%
                                4



                                2



                                0
                                     1      2       3       4       5      6        7        8
                                                      Number of processors
                                     (a) Speedup with 0%, 2%, 5%, and 10% sequential portions



                               2.5


                               2.0                                                               5%
                                                                                                 10%
                                                                                                 15%
            Relative speedup




                                                                                                 20%
                               1.5


                               1.0


                               0.5


                                0
                                     1      2       3       4       5       6       7      8
                                                     Number of processors
                                                   (b) Speedup with overheads
            Figure 18.5 Performance Effect of Multiple Cores


      However, software engineers have been addressing this problem and there are
numerous applications in which it is possible to effectively exploit a multicore sys-
tem. [MCDO05] reports on a set of database applications, in which great attention
was paid to reducing the serial fraction within hardware architectures, operating
systems, middleware, and the database application software. Figure 18.6 shows the
result. As this example shows, database management systems and database applica-
tions are one area in which multicore systems can be used effectively. Many kinds of
servers can also effectively use the parallel multicore organization, because servers
typically handle numerous relatively independent transactions in parallel.
```


## PDF page 715

```text
                     64
                                                                       Oracle DSS 4-way join
                                                                       TMC data mining
                                                                       DB2 DSS scan & aggs
                                                                       Oracle ad hoc insurance OLTP
                     48




                                                      g
                                                    lin
                                                 ca
                                               ts
                                            ec
           scaling




                                           rf
                                          pe
                     32




                     16




                      0
                          0     16         32             48      64
                                      Number of CPUs
           Figure 18.6        Scaling of Database Workloads on Multiple-Processor Hardware

             In addition to general-purpose server software, a number of classes of applica-
       tions benefit directly from the ability to scale throughput with the number of cores.
       [MCDO06] lists the following examples:
          • Multithreaded native applications: Multithreaded applications are character-
            ized by having a small number of highly threaded processes. Examples of
            threaded applications include Lotus Domino or Siebel CRM (Customer Rela-
            tionship Manager).
          • Multiprocess applications: Multiprocess applications are characterized by the
            presence of many single-threaded processes. Examples of multi-process appli-
            cations include the Oracle database, SAP, and PeopleSoft.
          • Java applications: Java applications embrace threading in a fundamental way.
            Not only does the Java language greatly facilitate multithreaded applications,
            but the Java Virtual Machine is a multithreaded process that provides schedul-
            ing and memory management for Java applications. Java applications that can
            benefit directly from multicore resources include application servers such as
            Sun’s Java Application Server, BEA’s Weblogic, IBM’s Websphere, and the
            open-source Tomcat application server. All applications that use a Java 2 Plat-
            form, Enterprise Edition (J2EE platform) application server can immediately
            benefit from multicore technology.
          • Multiinstance applications: Even if an individual application does not scale to
            take advantage of a large number of threads, it is still possible to gain from
            multicore architecture by running multiple instances of the application in par-
            allel. If multiple application instances require some degree of isolation, virtu-
            alization technology (for the hardware of the operating system) can be used to
            provide each of them with its own separate and secure environment.
```


## PDF page 716

```text
Application Example:Valve Game Software
Valve is an entertainment and technology company that has developed a number of
popular games, as well as the Source engine, one of the most widely played game en-
gines available. Source is an animation engine used by Valve for its games and li-
censed for other game developers.
      In recent years, Valve has reprogrammed the Source engine software to use
multithreading to exploit the power of multicore processor chips from Intel and
AMD [REIM06]. The revised Source engine code provides more powerful support
for Valve games such as Half Life 2.
      From Valve’s perspective, threading granularity options are defined as fol-
lows [HARR06]:
   • Coarse threading: Individual modules, called systems, are assigned to individual
     processors. In the Source engine case, this would mean putting rendering on one
     processor,AI (artificial intelligence) on another, physics on another, and so on.This
     is straightforward. In essence, each major module is single threaded and the princi-
     pal coordination involves synchronizing all the threads with a timeline thread.
   • Fine-grained threading: Many similar or identical tasks are spread across mul-
     tiple processors. For example, a loop that iterates over an array of data can be
     split up into a number of smaller parallel loops in individual threads that can
     be scheduled in parallel.
   • Hybrid threading: This involves the selective use of fine-grain threading for
     some systems and single threading for other systems.
       Valve found that through coarse threading, it could achieve up to twice the perfor-
mance across two processors compared to executing on a single processor. But this per-
formance gain could only be achieved with contrived cases. For real-world gameplay, the
improvement was on the order of a factor of 1.2. Valve also found that effective use of
fine-grain threading was difficult.The time per work unit can be variable, and managing
the timeline of outcomes and consequences involved complex programming.
       Valve found that a hybrid threading approach was the most promising and
would scale the best as multicore systems with eight or sixteen processors became
available. Valve identified systems that operate very effectively being permanently
assigned to a single processor. An example is sound mixing, which has little user in-
teraction, is not constrained by the frame configuration of windows, and works on its
own set of data. Other modules, such as scene rendering, can be organized into a
number of threads so that the module can execute on a single processor but achieve
greater performance as it is spread out over more and more processors.
       Figure 18.7 illustrates the thread structure for the rendering module. In this hi-
erarchical structure, higher-level threads spawn lower-level threads as needed. The
rendering module relies on a critical part of the Source engine, the world list, which
is a database representation of the visual elements in the game’s world. The first
task is to determine what are the areas of the world that need to be rendered. The
next task is to determine what objects are in the scene as viewed from multiple an-
gles. Then comes the processor-intensive work. The rendering module has to work
out the rendering of each object from multiple points of view, such as the player’s
view, the view of TV monitors, and the point of view of reflections in water.
```


## PDF page 717

```text
                                              Render



        Skybox                 Main view                       Monitor                      Etc.


                                Scene list


                                             For each object


                                                                  Particles


                                                                              Sim and draw


                                                                 Character


                                                                               Bone setup


                                                                                 Draw


                                                                    Etc.

 Figure 18.7 Hybrid Threading for Rendering Module


              Some of the key elements of the threading strategy for the rendering module
       are listed in [LEON07] and include the following:
          • Construct scene-rendering lists for multiple scenes in parallel (e.g., the world
            and its reflection in water).
          • Overlap graphics simulation.
          • Compute character bone transformations for all characters in all scenes in parallel.
          • Allow multiple threads to draw in parallel.
              The designers found that simply locking key databases, such as the world list, for
       a thread was too inefficient. Over 95% of the time, a thread is trying to read from a data
       set, and only 5% of the time at most is spent in writing to a data set.Thus, a concurrency
       mechanism known as the single-writer-multiple-readers model works effectively.


 18.3 MULTICORE ORGANIZATION

       At a top level of description, the main variables in a multicore organization are as follows:
          • The number of core processors on the chip
          • The number of levels of cache memory
          • The amount of cache memory that is shared
```


## PDF page 718

```text
          CPU Core 1          CPU Core n           CPU Core 1             CPU Core n


          L1-D L1-I           L1-D L1-I            L1-D L1-I              L1-D L1-I

                                                    L2 cache               L2 cache

             L2 cache             I/O
                                                    Main memory            I/O
           Main memory
                                                        (b) Dedicated L2 cache
               (a) Dedicated L1 cache




          CPU Core 1          CPU Core n           CPU Core 1             CPU Core n

                                                   L1-D L1-I              L1-D L1-I
          L1-D L1-I           L1-D L1-I
                                                    L2 cache               L2 cache
                       L2 cache                                L3 cache



           Main memory            I/O               Main memory            I/O

                (c) Shared L2 cache                      (d ) Shared L3 cache
       Figure 18.8 Multicore Organization Alternatives


      Figure 18.8 shows four general organizations for multicore systems. Figure 18.8a is
an organization found in some of the earlier multicore computer chips and is still seen in
embedded chips. In this organization, the only on-chip cache is L1 cache, with each core
having its own dedicated L1 cache. Almost invariably, the L1 cache is divided into in-
struction and data caches.An example of this organization is the ARM11 MPCore.
      The organization of Figure 18.8b is also one in which there is no on-chip cache
sharing. In this, there is enough area available on the chip to allow for L2 cache. An
example of this organization is the AMD Opteron. Figure 18.8c shows a similar allo-
cation of chip space to memory, but with the use of a shared L2 cache. The Intel
Core Duo has this organization. Finally, as the amount of cache memory available
on the chip continues to grow, performance considerations dictate splitting off a sep-
arate, shared L3 cache, with dedicated L1 and L2 caches for each core processor.
The Intel Core i7 is an example of this organization.
      The use of a shared L2 cache on the chip has several advantages over exclusive
reliance on dedicated caches:
  1. Constructive interference can reduce overall miss rates. That is, if a thread on
     one core accesses a main memory location, this brings the frame containing
     the referenced location into the shared cache. If a thread on another core soon
     thereafter accesses the same memory block, the memory locations will already
     be available in the shared on-chip cache.
```


## PDF page 719

```text
         2. A related advantage is that data shared by multiple cores is not replicated at the
            shared cache level.
         3. With proper frame replacement algorithms, the amount of shared cache allocated to
            each core is dynamic,so that threads that have a less locality can employ more cache.
         4. Interprocessor communication is easy to implement, via shared memory locations.
         5. The use of a shared L2 cache confines the cache coherency problem to the L1
            cache level, which may provide some additional performance advantage.
             A potential advantage to having only dedicated L2 caches on the chip is that
       each core enjoys more rapid access to its private L2 cache. This is advantageous for
       threads that exhibit strong locality.
             As both the amount of memory available and the number of cores grow, the
       use of a shared L3 cache combined with either a shared L2 cache or dedicated per-
       core L2 caches seems likely to provide better performance than simply a massive
       shared L2 cache.
             Another organizational design decision in a multicore system is whether the
       individual cores will be superscalar or will implement simultaneous multithreading
       (SMT). For example, the Intel Core Duo uses superscalar cores, whereas the Intel
       Core i7 uses SMT cores. SMT has the effect of scaling up the number of hardware-
       level threads that the multicore system supports. Thus, a multicore system with four
       cores and SMT that supports four simultaneous threads in each core appears the
       same to the application level as a multicore system with 16 cores. As software is de-
       veloped to more fully exploit parallel resources, an SMT approach appears to be
       more attractive than a superscalar approach.


 18.4 INTEL X86 MULTICORE ORGANIZATION

       Intel has introduced a number of multicore products in recent years. In this section,
       we look at two examples: the Intel Core Duo and the Intel Core i7.

       Intel Core Duo
       The Intel Core Duo, introduced in 2006, implements two x86 superscalar processors
       with a shared L2 cache (Figure 18.8c).
              The general structure of the Intel Core Duo is shown in Figure 18.9. Let us
       consider the key elements starting from the top of the figure. As is common in mul-
       ticore systems, each core has its own dedicated L1 cache. In this case, each core has
       a 32-KB instruction cache and a 32-KB data cache.
              Each core has an independent thermal control unit. With the high transistor
       density of today’s chips, thermal management is a fundamental capability, especially
       for laptop and mobile systems. The Core Duo thermal control unit is designed to
       manage chip heat dissipation to maximize processor performance within thermal
       constraints. Thermal management also improves ergonomics with a cooler system
       and lower fan acoustic noise. In essence, the thermal management unit monitors dig-
       ital sensors for high-accuracy die temperature measurements. Each core can be de-
       fined as in independent thermal zone. The maximum temperature for each thermal
```


## PDF page 720

```text
                        32-kB L1 Caches




                                                                                               32-kB L1 Caches
                                                       Arch. state


                                                                     Arch. state
                                          Execution




                                                                                   Execution
                                          resources




                                                                                   resources
                               Thermal control                               Thermal control

                                          APIC                                     APIC



                                              Power management logic



                                                 2 MB L2 shared cache


                                                      Bus interface




                                                      Front-side bus


                     Figure 18.9 Intel Core Duo Block Diagram


zone is reported separately via dedicated registers that can be polled by software. If
the temperature in a core exceeds a threshold, the thermal control unit reduces the
clock rate for that core to reduce heat generation.
      The next key element of the Core Duo organization is the Advanced Pro-
grammable Interrupt Controller (APIC). The APIC performs a number of func-
tions, including the following:
  1. The APIC can provide interprocessor interrupts, which allow any process to inter-
     rupt any other processor or set of processors. In the case of the Core Duo, a thread
     in one core can generate an interrupt, which is accepted by the local APIC, routed
     to the APIC of the other core, and communicated as an interrupt to the other core.
  2. The APIC accepts I/O interrupts and routes these to the appropriate core.
  3. Each APIC includes a timer, which can be set by the OS to generate an inter-
     rupt to the local core.
      The power management logic is responsible for reducing power consumption
when possible, thus increasing battery life for mobile platforms, such as laptops. In
essence, the power management logic monitors thermal conditions and CPU activ-
ity and adjusts voltage levels and power consumption appropriately. It includes an
advanced power-gating capability that allows for an ultra fine-grained logic control
that turns on individual processor logic subsystems only if and when they are needed.
```


## PDF page 721

```text
       Additionally, many buses and arrays are split so that data required in some modes of
       operation can be put in a low power state when not needed.
             The Core Duo chip includes a shared 2-MB L2 cache. The cache logic allows
       for a dynamic allocation of cache space based on current core needs, so that one
       core can be assigned up to 100% of the L2 cache. The L2 cache includes logic to sup-
       port the MESI protocol for the attached L1 caches. The key point to consider is
       when a cache write is done at the L1 level. A cache line gets the M state when a
       processor writes to it; if the line is not in E or M-state prior to writing it, the cache
       sends a Read-For-Ownership (RFO) request that ensures that the line exists in the
       L1 cache and is in the I state in the other L1 cache. The Intel Core Duo extends this
       protocol to take into account the case when there are multiple Core Duo chips or-
       ganized as a symmetric multiprocessor (SMP) system. The L2 cache controller allow
       the system to distinguish between a situation in which data are shared by the two
       local cores, but not with the rest of the world, and a situation in which the data are
       shared by one or more caches on the die as well as by an agent on the external bus
       (can be another processor). When a core issues an RFO, if the line is shared only by
       the other cache within the local die, we can resolve the RFO internally very fast,
       without going to the external bus at all. Only if the line is shared with another agent
       on the external bus do we need to issue the RFO externally.
             The bus interface connects to the external bus, known as the Front Side Bus,
       which connects to main memory, I/O controllers, and other processor chips.

       Intel Core i7
       The Intel Core i7, introduced in November of 2008, implements four x86 SMT proces-
       sors, each with a dedicated L2 cache, and with a shared L3 cache (Figure 18.8d).
              The general structure of the Intel Core i7 is shown in Figure 18.10. Each core
       has its own dedicated L2 cache and the four cores share an 8-MB L3 cache. One
       mechanism Intel uses to make its caches more effective is prefetching, in which




                              Core 0       Core 1      Core 2          Core 3


                            32-kB I&D    32-kB I&D   32-kB I&D       32-kB I&D
                            L1 Caches    L1 Caches   L1 Caches       L1 Caches

                             256-kB        256-kB     256-kB           256-kB
                            L2 Cache      L2 Cache   L2 Cache         L2 Cache

                                                 8-MB
                                                L3 Cache

                                DDR3 Memory                    QuickPath
                                 controllers                  interconnect



                               3  8B @ 1.33 GT/s          4  20b @ 6.4 GT/s
                         Figure 18.10   Intel Core i7 Block Diagram
```


## PDF page 722

```text
   Table 18.1 Cache Latency (in clock cycles)

            CPU            Clock Frequency         L1 Cache      L2 Cache        L3 Cache

       Core 2 Quad              2.66 GHz            3 cycles      15 cycles         —

       Core i7                  2.66 GHz            4 cycles      11 cycles      39 cycles


   the hardware examines memory access patterns and attempts to fill the caches spec-
   ulatively with data that’s likely to be requested soon. It is interesting to compare the
   performance of this three-level on chip cache organization with a comparable two-
   level organization from Intel. Table 18.1 shows the cache access latency, in terms of
   clock cycles for two Intel multicore systems running at the same clock frequency.
   The Core 2 Quad has a shared L2 cache, similar to the Core Duo. The Core i7 im-
   proves on L2 cache performance with the use of the dedicated L2 caches, and pro-
   vides a relatively high-speed access to the L3 cache.
         The Core i7 chip supports two forms of external communications to other
   chips. The DDR3 memory controller brings the memory controller for the DDR
   main memory2 onto the chip. The interface supports three channels that are 8 bytes
   wide for a total bus width of 192 bits, for an aggregate data rate of up to 32 GB/s.
   With the memory controller on the chip, the Front Side Bus is eliminated.
         The QuickPath Interconnect (QPI) is a cache-coherent, point-to-point link
   based electrical interconnect specification for Intel processors and chipsets. It en-
   ables high-speed communications among connected processor chips. The QPI link
   operates at 6.4 GT/s (transfers per second). At 16 bits per transfer, that adds up to
   12.8 GB/s, and since QPI links involve dedicated bidirectional pairs, the total band-
   width is 25.6 GB/s.


18.5 ARM11 MPCore

   The ARM11 MPCore is a multicore product based on the ARM11 processor family.
   The ARM11 MPCore can be configured with up to four processors, each with its
   own L1 instruction and data caches, per chip. Table 18.1 lists the configurable op-
   tions for the system, including the default values.
         Figure 18.11 presents a block diagram of the ARM11 MPCore. The key ele-
   ments of the system are as follows:
         • Distributed interrupt controller (DIC): Handles interrupt detection and inter-
           rupt prioritization. The DIC distributes interrupts to individual processors.
         • Timer: Each CPU has its own private timer that can generate interrupts.
         • Watchdog: Issues warning alerts in the event of software failures. If the watch-
           dog is enabled, it is set to a predetermined value and counts down to 0. It is pe-
           riodically reset. If the watchdog value reaches zero, an alert is issued.
         • CPU interface: Handles interrupt acknowledgement, interrupt masking, and
           interrupt completion acknowledgement.

   2
    The DDR synchronous RAM memory is discussed in Chapter 5.
```


## PDF page 723

```text
                                                                                                                Per CPU private
                                                                                                                 fast interrupt
                                                            Distributed                Configurable               (FIQ) lines
                                                             interrupt                 number of
                                                            controller                 hardware
                                                                                       interrupt lines




               Timer         CPU          Timer         CPU          Timer         CPU           Timer         CPU
                            inter-                     inter-                     inter-                      inter-
               Wdog          face         Wdog          face         Wdog          face           Wdog         face

                           IRQ                        IRQ                        IRQ                         IRQ




                  CPU/VFP                    CPU/VFP                    CPU/VFP                     CPU/VFP

                 L1 memory                  L1 memory                  L1 memory                   L1 memory


              Instruction                Instruction                Instruction                 Instruction
                          Coherency                  Coherency                  Coherency                   Coherency
               and data                   and data                   and data                    and data
                          control bits               control bits               control bits                control bits
              64-bit bus                 64-bit bus                 64-bit bus                  64-bit bus




                                                   Snoop control unit (SCU)



                                              Read/write               Optional 2nd R/W
                                              64-bit bus                   64-bit bus



          Figure 18.11 ARM11 MPCore Processor Block Diagram


          • CPU: A single ARM11 processor. Individual CPUs are referred to as MP11
            CPUs.
          • Vector floating-point (VFP) unit: A coprocessor that implements floating-
            point operations in hardware.
          • L1 cache: Each CPU has its own dedicated L1 data cache and L1 instruction cache.
          • Snoop control unit (SCU): Responsible for maintaining coherency among L1
            data caches.

       Interrupt Handling
       The Distributed Interrupt Controller (DIC) collates interrupts from a large number
       of sources. It provides
          • Masking of interrupts
          • Prioritization of the interrupts
          • Distribution of the interrupts to the target MP11 CPUs
```


## PDF page 724

```text
   • Tracking the status of interrupts
   • Generation of interrupts by software
      The DIC is a single functional unit that is placed in the system alongside MP11
CPUs. This enables the number of interrupts supported in the system to be indepen-
dent of the MP11 CPU design. The DIC is memory mapped; that is, control registers
for the DIC are defined relative to a main memory base address. The DIC is ac-
cessed by the MP11 CPUs using a private interface through the SCU.
      The DIC is designed to satisfy two functional requirements:
   • Provide a means of routing an interrupt request to a single CPU or multiple
     CPUs, as required.
   • Provide a means of interprocessor communication so that a thread on one
     CPU can cause activity by a thread on another CPU.
      As an example that makes use of both requirements, consider a multithreaded
application that has threads running on multiple processors. Suppose the applica-
tion allocates some virtual memory. To maintain consistency, the operating system
must update memory translation tables on all processors. The OS could update the
tables on the processor where the virtual memory allocation took place, and then
issue an interrupt to all the other processors running this application. The other
processors could then use this interrupt’s ID to determine that they need to update
their memory translation tables.
      The DIC can route an interrupt to one or more CPUs in the following three ways:
   • An interrupt can be directed to a specific processor only.
   • An interrupt can be directed to a defined group of processors. The MPCore
     views the first processor to accept the interrupt, typically the least loaded, as
     being best positioned to handle the interrupt.
   • An interrupt can be directed to all processors.
      From the point of view of software running on a particular CPU, the OS can gen-
erate an interrupt to all but self, to self, or to specific other CPUs. For communication
between threads running on different CPUs, the interrupt mechanism is typically com-
bined with shared memory for message passing. Thus, when a thread is interrupted by
an interprocessor communication interrupt, it reads from the appropriate block of
shared memory to retrieve a message from the thread that triggered the interrupt. A
total of 16 interrupt IDs per CPU are available for interprocessor communication.
      From the point of view of an MP11 CPU, an interrupt can be
   • Inactive: An Inactive interrupt is one that is nonasserted, or which in a multi-
     processing environment has been completely processed by that CPU but can
     still be either Pending or Active in some of the CPUs to which it is targeted,
     and so might not have been cleared at the interrupt source.
   • Pending: A Pending interrupt is one that has been asserted, and for which pro-
     cessing has not started on that CPU.
   • Active: An Active interrupt is one that has been started on that CPU, but pro-
     cessing is not complete. An Active interrupt can be pre-empted when a new in-
     terrupt of higher priority interrupts MP11 CPU interrupt processing.
```


## PDF page 725

```text
                  Interrupts come from the following sources:
             • Interprocessor interrupts (IPIs): Each CPU has private interrupts, ID0-ID15,
               that can only be triggered by software. The priority of an IPI depends on the
               receiving CPU, not the sending CPU.
             • Private timer and/or watchdog interrupts: These use interrupt IDs 29 and 30.
             • Legacy FIQ line: In legacy IRQ mode, the legacy FIQ pin, on a per CPU basis,
               bypasses the Interrupt Distributor logic and directly drives interrupt requests
               into the CPU.
             • Hardware interrupts: Hardware interrupts are triggered by programmable
               events on associated interrupt input lines. CPUs can support up to 224 inter-
               rupt input lines. Hardware interrupts start at ID32.
               Figure 18.12 is a block diagram of the DIC. The DIC is configurable to support
         between 0 and 255 hardware interrupt inputs. The DIC maintains a list of interrupts,
         showing their priority and status. The Interrupt Distributor transmits to each CPU
         Interface the highest Pending interrupt for that interface. It receives back the infor-
         mation that the interrupt has been acknowledged, and can then change the status of
         the corresponding interrupt. The CPU Interface also transmits End of Interrupt



                       Private bus                                         Core acknowledge and
                       read/write                                          End of interrupt (EOI) information
                                                                           from CPU interface


                         Decoder


                                                                    Top priority interrupts
                    Priority       Status
                                                             Interrupt number      Priority
                                                                        MP11 CPU 0



                                                             Interrupt number      Priority
                                                                        MP11 CPU 1
                                                                                                     IRQ request
                                                                                                     to each CPU
      Interrupt                             Prioritization                                             interface
      interface                             and selection
                                                             Interrupt number      Priority
                                                                        MP11 CPU 2



                                                             Interrupt number      Priority
                                                                        MP11 CPU 3


                      Interrupt list
Figure 18.12 Interrupt Distributor Block Diagram
```


## PDF page 726

```text
Table 18.2 ARM11 MPCore Configurable Options

                Feature                          Range of Options           Default Value

 Processors                             1 to 4                                4
 Instruction cache size per processor   16 KB, 32 KB, or 64 KB                32 KB
 Data cache size per processor          16 KB, 32 KB, or 64 KB                32 KB
 Master ports                           1 or 2                                2
 Width of interrupt bus                 0 to 224 by increments of 32 pins     32 pins
 Vector floating point (VFP)            Included or not                       Included
 coprocessor per processor



Information (EOI), which enables the Interrupt Distributor to update the status of
this interrupt from Active to Inactive.

Cache Coherency
The MPCore’s Snoop Control Unit (SCU) is designed to resolve most of the tradi-
tional bottlenecks related to access to shared data and the scalability limitation in-
troduced by coherence traffic.
       The L1 cache coherency scheme is based on the MESI protocol described in
Chapter 17. The SCU monitors operations shared data to optimize MESI state mi-
gration. The SCU introduces three types of optimization: direct data intervention,
duplicated tag RAMs, and migratory lines.
       Direct data intervention (DDI) enables copying clean data from one CPU L1
data cache to another CPU L1 data cache without accessing external memory. This
reduces read after read activity from the Level 1 cache to the Level 2 cache. Thus, a
local L1 cache miss is resolved in a remote L1 cache rather than from access to the
shared L2 cache.
       Recall that main memory location of each line within a cache is identified by a
tag for that line.The tags can be implemented as a separate block of RAM of the same
length as the number of lines in the cache. In the SCU, duplicated tag RAMs are du-
plicated versions of L1 tag RAMs used by the SCU to check for data availability be-
fore sending coherency commands to the relevant CPUs. Coherency commands are
sent only to CPUs that must update their coherent data cache. This reduces the power
consumption and performance impact from snooping into and manipulating each
processor’s cache on each memory update. Having tag data available locally lets the
SCU limit cache manipulations to processors that have cache lines in common.
       The migratory lines feature enables moving dirty data from one CPU to another
without writing to L2 and reading the data back in from external memory. The opera-
tion can be described as follows. In a typical MESI protocol, one processor has a mod-
ified line and another processor attempts to read that line, the following actions occur:
  1. The line contents are transferred from the modified line to the processor that
     initiated the read.
  2. The line contents are read back to main memory.
  3. The line is put in the shared state in both caches.
```


## PDF page 727

```text
             The MPCore SCU handles this situation differently. The SCU monitors the
       system for a migratory line. If one processor has a modified line, and another
       processor reads then writes to it, the SCU assumes such a location will experience
       this same operation in the future. As this operation starts again, the SCU will auto-
       matically move the cache line directly to an invalid state rather than expending en-
       ergy moving it first into the shared state. This optimization also causes the processor
       to transfer the cache line directly to the other processor without intervening exter-
       nal memory operations.



 18.6 RECOMMENDED READING AND WEB SITE

       Two books that provide good coverage of the issues in this chapter are [OLUK07] and
       [JERR05]. [GOCH06] and [MEND06] describe the Intel Core Duo. [FOG08b] provides a
       detailed description of the Core Duo pipeline architecture.
             [ARM08b] provides thorough coverage of the ARM Cortex-A8 pipeline. [HIRA07]
       and [GOOD05] are good overview articles.


        ARM08b ARM Limited. ARM11 MPCore Processor Technical Reference Manual.
            ARM DDI 0360E, 2008. www.arm.com
        FOG08b Fog, A. The Microarchitecture of Intel and AMD CPUs. Copenhagen
            University College of Engineering, 2008. http://www.agner.org/optimize/
        GOCH06 Gochman, S., et al. “Introduction to Intel Core Duo Processor Architecture.”
            Intel Technology Journal, May 2006.
        GOOD05 Goodacre, J., and Sloss, A. “Parallelism and the ARM Instruction Set
            Architecture.” Computer, July 2005.
        HIRA07 Hirata, K., and Goodacre, J. “ARM MPCore: The Streamlined and Scalable
            ARM11 processor core.” Proceedings, 2007 Conference on Asia South Pacific Design
            Automation, 2007.
        JERR05 Jerraya, A., and Wolf, W., eds. Multiprocessor Systems-on-Chips. San Francisco:
            Morgan Kaufmann, 2005.
        MEND06 Mendelson, A., et al. “CMP Implementation in Systems Based on the Intel
            Core Duo Processor.” Intel Technology Journal, May 2006.
        OLUK07 Olukotun, K.; Hammond, L.; and Laudon, J. Chip Multiprocessor Architecture:
            Techniques to Improve Throughput and Latency. San Rafael, CA: Morgan &
            Claypool, 2007.




         Recommended Web site:
          • Multicore Association: Vendor organization promoting the development of and use of
            multicore technology.
```


## PDF page 728

```text
 18.7 KEY TERMS, REVIEW QUESTIONS, AND PROBLEMS

Key Terms

 Amdahl’s law                  multicore                                   superscalar
 chip multiprocessor           simultaneous multithreading (SMT)


        Review Questions
         18.1   Summarize the differences among simple instruction pipelining, superscalar, and si-
                multaneous multithreading.
         18.2   Give several reasons for the choice by designers to move to a multicore organization
                rather than increase parallelism within a single processor.
         18.3   Why is there a trend toward given an increasing fraction of chip area to cache memory?
         18.4   List some examples of applications that benefit directly from the ability to scale
                throughput with the number of cores.
         18.5   At a top level, what are the main design variables in a multicore organization?
         18.6   List some advantages of a shared L2 cache among cores compared to separate dedi-
                cated L2 caches for each core.


        Problems
         18.1   Consider the following problem. A designer has available a chip and decided what
                fraction of the chip will be devoted to cache memory (L1, L2, L3). The remainder of
                the chip can be devoted to a single complex superscalar and/or SMT core or multiple
                somewhat simpler cores. Define the following parameters:
                n = maximum number of cores that can be contained on the chip
                k = actual number of cores implemented (1 … k … n, where r = n/k is an integer)
                perf(r) = sequential performance gain by using the resources equivalent to r cores
                to form a single processor, where perf(1) = 1.
                f = fraction of software that is parallelizable across multiple cores.
                Thus, if we construct a chip with n cores, we expect each core to provide sequential per-
                formance of 1 and for the n cores to be able to exploit parallelism up to a degree of n par-
                allel threads. Similarly, if the chip has k cores, then each core should exhibit a performance
                of perf(r) and the chip is able to exploit parallelism up to a degree of k parallel threads.
                We can modify Amdhal’s law (Equation 18.1) to reflect this situation as follows:

                                                         1
                                 Speedup =
                                                1 - f       f * r
                                                       +
                                               perf(r)   perf(r) * n

                a. Justify this modification of Amdahl’s law.
                b. Using Pollack’s rule, we set perf(r) = 1r. Let n = 16. We want to plot speedup
                   as a function of r for f = 0.5; f = 0.9; f = 0.975; f = 0.99; f = 0.999. The results
                   are available in a document at this book’s Web site (multicore-performance.pdf).
                   What conclusions can you draw?
                c. Repeat part (b) for n = 256.
```


## PDF page 729

```text
        18.2   The technical reference manual for the ARM11 MPCore says that the Distributed In-
               terrupt Controller is memory mapped. That is, the core processors use memory
               mapped I/O to communicate with the DIC. Recall from Chapter 7 that with memory-
               mapped I/O, there is a single address space for memory locations and I/O devices. The
               processor treats the status and data registers of I/O modules as memory locations and
               uses the same machine instructions to access both memory and I/O devices. Based on
               this information, what path through the block diagram of Figure 18.11 is used for the
               core processors to communicate with the DIC?
```
