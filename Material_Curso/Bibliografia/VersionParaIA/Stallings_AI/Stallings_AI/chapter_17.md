# Parallel Processing

Source: William Stallings, Computer Organization and Architecture, 8th edition (2010).


## PDF page 651

```text
                                          CHAPTER

PARALLEL PROCESSING
      17.1 Multiple Processor Organizations
                 Types of Parallel Processor Systems
                 Parallel Organizations
      17.2 Symmetric Multiprocessors
                 Organization
                 Multiprocessor Operating System Design Considerations
                 A Mainframe SMP
      17.3 Cache Coherence and the Mesi Protocol
                 Software Solutions
                 Hardware Solutions
                 The MESI Protocol
      17.4 Multithreading and Chip Multiprocessors
                 Implicit and Explicit Multithreading
                 Approaches to Explicit Multithreading
                 Example Systems
      17.5 Clusters
                 Cluster Configurations
                 Operating System Design Issues
                 Cluster Computer Architecture
                 Blade Servers
                 Clusters Compared to SMP
      17.6 Nonuniform Memory Access
                 Motivation
                 Organization
                 NUMA Pros and Cons
      17.7 Vector Computation
                 Approaches to Vector Computation
                 IBM 3090 Vector Facility
      17.8 Recommended Reading and Web Site
      17.9 Key Terms, Review Questions, and Problems
628
```


## PDF page 652

```text
                                                         PARALLEL PROCESSING          629


                                 KEY POINTS
 ◆ A traditional way to increase system performance is to use multiple proces-
   sors that can execute in parallel to support a given workload. The two most
   common multiple-processor organizations are symmetric multiprocessors
   (SMPs) and clusters. More recently, nonuniform memory access (NUMA)
   systems have been introduced commercially.
 ◆ An SMP consists of multiple similar processors within the same computer,
   interconnected by a bus or some sort of switching arrangement. The most
   critical problem to address in an SMP is that of cache coherence. Each
   processor has its own cache and so it is possible for a given line of data to be
   present in more than one cache. If such a line is altered in one cache, then
   both main memory and the other cache have an invalid version of that line.
   Cache coherence protocols are designed to cope with this problem.
 ◆ When more than one processor are implemented on a single chip, the con-
   figuration is referred to as chip multiprocessing. A related design scheme is
   to replicate some of the components of a single processor so that the
   processor can execute multiple threads concurrently; this is known as a
   multithreaded processor.
 ◆ A cluster is a group of interconnected, whole computers working together
   as a unified computing resource that can create the illusion of being one
   machine. The term whole computer means a system that can run on its own,
   apart from the cluster.
 ◆ A NUMA system is a shared-memory multiprocessor in which the access
   time from a given processor to a word in memory varies with the location of
   the memory word.
 ◆ A special-purpose type of parallel organization is the vector facility, which
   is tailored to the processing of vectors or arrays of data.



Traditionally, the computer has been viewed as a sequential machine. Most computer
programming languages require the programmer to specify algorithms as sequences
of instructions. Processors execute programs by executing machine instructions in a
sequence and one at a time. Each instruction is executed in a sequence of operations
(fetch instruction, fetch operands, perform operation, store results).
       This view of the computer has never been entirely true. At the micro-operation
level, multiple control signals are generated at the same time. Instruction pipelining, at
least to the extent of overlapping fetch and execute operations, has been around for a long
time. Both of these are examples of performing functions in parallel. This approach is
taken further with superscalar organization, which exploits instruction-level parallelism.
With a superscalar machine, there are multiple execution units within a single processor,
and these may execute multiple instructions from the same program in parallel.
       As computer technology has evolved, and as the cost of computer hardware has
dropped, computer designers have sought more and more opportunities for parallelism,
```


## PDF page 653

```text
       usually to enhance performance and, in some cases, to increase availability. After an
       overview, this chapter looks at some of the most prominent approaches to parallel or-
       ganization. First, we examine symmetric multiprocessors (SMPs), one of the earliest
       and still the most common example of parallel organization. In an SMP organization,
       multiple processors share a common memory. This organization raises the issue of
       cache coherence, to which a separate section is devoted. Then we describe clusters,
       which consist of multiple independent computers organized in a cooperative fashion.
       Next, the chapter examines multithreaded processors and chip multiprocessors. Clus-
       ters have become increasingly common to support workloads that are beyond the
       capacity of a single SMP. Another approach to the use of multiple processors that we
       examine is that of nonuniform memory access (NUMA) machines. The NUMA
       approach is relatively new and not yet proven in the marketplace, but is often consid-
       ered as an alternative to the SMP or cluster approach. Finally, this chapter looks at
       hardware organizational approaches to vector computation. These approaches opti-
       mize the ALU for processing vectors or arrays of floating-point numbers. They are
       common on the class of systems known as supercomputers.



 17.1 MULTIPLE PROCESSOR ORGANIZATIONS

       Types of Parallel Processor Systems
       A taxonomy first introduced by Flynn [FLYN72] is still the most common way of
       categorizing systems with parallel processing capability. Flynn proposed the follow-
       ing categories of computer systems:
          • Single instruction, single data (SISD) stream: A single processor executes a
            single instruction stream to operate on data stored in a single memory.
            Uniprocessors fall into this category.
          • Single instruction, multiple data (SIMD) stream: A single machine instruction
            controls the simultaneous execution of a number of processing elements on a
            lockstep basis. Each processing element has an associated data memory, so
            that each instruction is executed on a different set of data by the different
            processors. Vector and array processors fall into this category, and are dis-
            cussed in Section 18.7.
          • Multiple instruction, single data (MISD) stream: A sequence of data is trans-
            mitted to a set of processors, each of which executes a different instruction se-
            quence. This structure is not commercially implemented.
          • Multiple instruction, multiple data (MIMD) stream: A set of processors simul-
            taneously execute different instruction sequences on different data sets. SMPs,
            clusters, and NUMA systems fit into this category.
             With the MIMD organization, the processors are general purpose; each is able
       to process all of the instructions necessary to perform the appropriate data transfor-
       mation. MIMDs can be further subdivided by the means in which the processors
       communicate (Figure 17.1). If the processors share a common memory, then each
       processor accesses programs and data stored in the shared memory, and processors
```


## PDF page 654

```text
                              Processor organizations




Single instruction,    Single instruction,    Multiple instruction,        Multiple instruction,
single data stream    multiple data stream     single data stream          multiple data stream
      (SISD)                (SIMD)                   (MISD)                      (MIMD)




   Uniprocessor


                       Vector      Array                       Shared memory           Distributed memory
                      processor   processor                    (tightly coupled)        (loosely coupled)




                                                                                             Clusters


                                               Symmetric                      Nonuniform
                                              multiprocessor                   memory
                                                 (SMP)                          access
                                                                               (NUMA)
Figure 17.1 A Taxonomy of Parallel Processor Architectures


        communicate with each other via that memory.The most common form of such system
        is known as a symmetric multiprocessor (SMP), which we examine in Section 17.2. In
        an SMP, multiple processors share a single memory or pool of memory by means of a
        shared bus or other interconnection mechanism; a distinguishing feature is that the
        memory access time to any region of memory is approximately the same for each
        processor.A more recent development is the nonuniform memory access (NUMA) or-
        ganization, which is described in Section 17.5.As the name suggests, the memory access
        time to different regions of memory may differ for a NUMA processor.
              A collection of independent uniprocessors or SMPs may be interconnected to
        form a cluster. Communication among the computers is either via fixed paths or via
        some network facility.

        Parallel Organizations
        Figure 17.2 illustrates the general organization of the taxonomy of Figure 17.1.
        Figure 17.2a shows the structure of an SISD. There is some sort of control unit (CU)
        that provides an instruction stream (IS) to a processing unit (PU). The processing
        unit operates on a single data stream (DS) from a memory unit (MU). With an
        SIMD, there is still a single control unit, now feeding a single instruction stream to
        multiple PUs. Each PU may have its own dedicated memory (illustrated in Figure
        17.2b), or there may be a shared memory. Finally, with the MIMD, there are multiple
        control units, each feeding a separate instruction stream to its own PU. The MIMD
```


## PDF page 655

```text
              IS               DS                                                      DS
   CU                  PU                MU                                   PU1              LM1


                   (a) SISD                                                            DS
                                                                              PU2              LM2
                                                                 IS             •
                                                        CU                      •
              IS               DS
  CU1                  PU1                                                      •
                                                                                       DS
                                                                              PUn              LMn
              IS               DS




                                         memory
  CU2                  PU2



                                         Shared
                                                              (b) SIMD (with distributed memory)
                        •
                        •                                         IS            DS
                        •                               CU1             PU1            LM1
              IS               DS




                                                                                                     Interconnection
  CUn                  PUn
                                                                  IS            DS




                                                                                                         network
                                                        CU2             PU2            LM2
         (c) MIMD (with shared memory)
                                                                          •
 CU  Control unit       SISD  Single instruction,                       •
 IS  Instruction stream       single data stream                        •
 PU  Processing unit    SIMD  Single instruction,               IS            DS
 DS  Data stream               multiple data stream    CUn             PUn            LMn
 MU  Memory unit        MIMD  Multiple instruction,
 LM  Local memory              multiple data stream            (d) MIMD (with distributed memory)

 Figure 17.2 Alternative Computer Organizations


         may be a shared-memory multiprocessor (Figure 17.2c) or a distributed-memory
         multicomputer (Figure 17.2d).
               The design issues relating to SMPs, clusters, and NUMAs are complex, involv-
         ing issues relating to physical organization, interconnection structures, interproces-
         sor communication, operating system design, and application software techniques.
         Our concern here is primarily with organization, although we touch briefly on oper-
         ating system design issues.


 17.2 SYMMETRIC MULTIPROCESSORS

         Until fairly recently, virtually all single-user personal computers and most worksta-
         tions contained a single general-purpose microprocessor. As demands for perfor-
         mance increase and as the cost of microprocessors continues to drop, vendors have
         introduced systems with an SMP organization. The term SMP refers to a computer
         hardware architecture and also to the operating system behavior that reflects that
         architecture. An SMP can be defined as a standalone computer system with the fol-
         lowing characteristics:
            1. There are two or more similar processors of comparable capability.
            2. These processors share the same main memory and I/O facilities and are in-
               terconnected by a bus or other internal connection scheme, such that memory
               access time is approximately the same for each processor.
```


## PDF page 656

```text
            3. All processors share access to I/O devices, either through the same channels or
               through different channels that provide paths to the same device.
            4. All processors can perform the same functions (hence the term symmetric).
            5. The system is controlled by an integrated operating system that provides in-
               teraction between processors and their programs at the job, task, file, and data
               element levels.
             Points 1 to 4 should be self-explanatory. Point 5 illustrates one of the contrasts
       with a loosely coupled multiprocessing system, such as a cluster. In the latter, the
       physical unit of interaction is usually a message or complete file. In an SMP, individ-
       ual data elements can constitute the level of interaction, and there can be a high de-
       gree of cooperation between processes.
             The operating system of an SMP schedules processes or threads across all of
       the processors. An SMP organization has a number of potential advantages over a
       uniprocessor organization, including the following:
            • Performance: If the work to be done by a computer can be organized so that
              some portions of the work can be done in parallel, then a system with multiple
              processors will yield greater performance than one with a single processor of
              the same type (Figure 17.3).



            Time


Process 1


Process 2


Process 3

                                  (a) Interleaving (multiprogramming, one processor)




Process 1


Process 2


Process 3

                         (b) Interleaving and overlapping (multiprocessing; multiple processors)




        Blocked                Running
Figure 17.3 Multiprogramming and Multiprocessing
```


## PDF page 657

```text
          • Availability: In a symmetric multiprocessor, because all processors can per-
            form the same functions, the failure of a single processor does not halt the ma-
            chine. Instead, the system can continue to function at reduced performance.
          • Incremental growth: A user can enhance the performance of a system by
            adding an additional processor.
          • Scaling: Vendors can offer a range of products with different price and per-
            formance characteristics based on the number of processors configured in
            the system.
       It is important to note that these are potential, rather than guaranteed, benefits. The
       operating system must provide tools and functions to exploit the parallelism in an
       SMP system.
              An attractive feature of an SMP is that the existence of multiple processors is
       transparent to the user. The operating system takes care of scheduling of threads or
       processes on individual processors and of synchronization among processors.

       Organization
       Figure 17.4 depicts in general terms the organization of a multiprocessor system.
       There are two or more processors. Each processor is self-contained, including a con-
       trol unit, ALU, registers, and, typically, one or more levels of cache. Each processor



               Processor        Processor     • • •        Processor




                                                                               I/O




                                                                               I/O

                                  Interconnection
                                      network
                                                                               • • •




                                                                               I/O




                                      Main memory


              Figure 17.4   Generic Block Diagram of a Tightly Coupled Multiprocessor
```


## PDF page 658

```text
     Processor                  Processor                                 Processor
                                                       • • •
         L1 cache                   L1 cache                                 L1 cache




       L2 cache                   L2 cache                                  L2 cache


                                                     Shared bus




                     Main                                                I/O
                    memory                         I/O                 adapter
                                                subsystem

                                                                         I/O
                                                                       adapter


                                                                         I/O
                                                                       adapter

Figure 17.5 Symmetric Multiprocessor Organization


       has access to a shared main memory and the I/O devices through some form of in-
       terconnection mechanism. The processors can communicate with each other
       through memory (messages and status information left in common data areas). It
       may also be possible for processors to exchange signals directly. The memory is
       often organized so that multiple simultaneous accesses to separate blocks of mem-
       ory are possible. In some configurations, each processor may also have its own pri-
       vate main memory and I/O channels in addition to the shared resources.
            The most common organization for personal computers, workstations, and
       servers is the time-shared bus. The time-shared bus is the simplest mechanism for
       constructing a multiprocessor system (Figure 17.5). The structure and interfaces are
       basically the same as for a single-processor system that uses a bus interconnection.
       The bus consists of control, address, and data lines. To facilitate DMA transfers from
       I/O processors, the following features are provided:
           • Addressing: It must be possible to distinguish modules on the bus to deter-
             mine the source and destination of data.
           • Arbitration: Any I/O module can temporarily function as “master.” A mecha-
             nism is provided to arbitrate competing requests for bus control, using some
             sort of priority scheme.
```


## PDF page 659

```text
          • Time-sharing: When one module is controlling the bus, other modules are locked
            out and must, if necessary, suspend operation until bus access is achieved.
             These uniprocessor features are directly usable in an SMP organization. In this
       latter case, there are now multiple processors as well as multiple I/O processors all
       attempting to gain access to one or more memory modules via the bus.
             The bus organization has several attractive features:
          • Simplicity: This is the simplest approach to multiprocessor organization. The
            physical interface and the addressing, arbitration, and time-sharing logic of
            each processor remain the same as in a single-processor system.
          • Flexibility: It is generally easy to expand the system by attaching more proces-
            sors to the bus.
          • Reliability: The bus is essentially a passive medium, and the failure of any
            attached device should not cause failure of the whole system.
             The main drawback to the bus organization is performance. All memory refer-
       ences pass through the common bus. Thus, the bus cycle time limits the speed of the
       system. To improve performance, it is desirable to equip each processor with a cache
       memory. This should reduce the number of bus accesses dramatically. Typically,
       workstation and PC SMPs have two levels of cache, with the L1 cache internal
       (same chip as the processor) and the L2 cache either internal or external. Some
       processors now employ a L3 cache as well.
             The use of caches introduces some new design considerations. Because each
       local cache contains an image of a portion of memory, if a word is altered in one
       cache, it could conceivably invalidate a word in another cache. To prevent this, the
       other processors must be alerted that an update has taken place. This problem is
       known as the cache coherence problem and is typically addressed in hardware rather
       than by the operating system. We address this issue in Section 17.4.

       Multiprocessor Operating System Design Considerations
       An SMP operating system manages processor and other computer resources so
       that the user perceives a single operating system controlling system resources. In
       fact, such a configuration should appear as a single-processor multiprogramming
       system. In both the SMP and uniprocessor cases, multiple jobs or processes may be
       active at one time, and it is the responsibility of the operating system to schedule
       their execution and to allocate resources. A user may construct applications that
       use multiple processes or multiple threads within processes without regard to
       whether a single processor or multiple processors will be available. Thus a multi-
       processor operating system must provide all the functionality of a multiprogram-
       ming system plus additional features to accommodate multiple processors. Among
       the key design issues:
          • Simultaneous concurrent processes: OS routines need to be reentrant to allow
            several processors to execute the same IS code simultaneously. With multiple
            processors executing the same or different parts of the OS, OS tables and
            management structures must be managed properly to avoid deadlock or in-
            valid operations.
```


## PDF page 660

```text
   • Scheduling: Any processor may perform scheduling, so conflicts must be
     avoided. The scheduler must assign ready processes to available processors.
   • Synchronization: With multiple active processes having potential access to
     shared address spaces or shared I/O resources, care must be taken to provide
     effective synchronization. Synchronization is a facility that enforces mutual
     exclusion and event ordering.
   • Memory management: Memory management on a multiprocessor must deal
     with all of the issues found on uniprocessor machines, as is discussed in
     Chapter 8. In addition, the operating system needs to exploit the available
     hardware parallelism, such as multiported memories, to achieve the best per-
     formance. The paging mechanisms on different processors must be coordi-
     nated to enforce consistency when several processors share a page or segment
     and to decide on page replacement.
   • Reliability and fault tolerance: The operating system should provide graceful
     degradation in the face of processor failure. The scheduler and other portions
     of the operating system must recognize the loss of a processor and restructure
     management tables accordingly.


A Mainframe SMP
Most PC and workstation SMPs use a bus interconnection strategy as depicted in
Figure 17.5. It is instructive to look at an alternative approach, which is used for a re-
cent implementation of the IBM zSeries mainframe family [SIEG04, MAK04],
called the z990. This family of systems spans a range from a uniprocessor with one
main memory card to a high-end system with 48 processors and 8 memory cards.
The key components of the configuration are shown in Figure 17.6:
   • Dual-core processor chip: Each processor chip includes two identical central
     processors (CPs).The CP is a CISC superscalar microprocessor, in which most of
     the instructions are hardwired and the rest are executed by vertical microcode.
     Each CP includes a 256-KB L1 instruction cache and a 256-KB L1 data cache.
   • L2 cache: Each L2 cache contains 32 MB. The L2 caches are arranged in clus-
     ters of five, with each cluster supporting eight processor chips and providing
     access to the entire main memory space.
   • System control element (SCE): The SCE arbitrates system communication,
     and has a central role in maintaining cache coherence.
   • Main store control (MSC): The MSCs interconnect the L2 caches and the
     main memory.
   • Memory card: Each card holds 32 GB of memory. The maximum configurable
     memory consists of 8 memory cards for a total of 256 GB. Memory cards in-
     terconnect to the MSC via synchronous memory interfaces (SMIs).
   • Memory bus adapter (MBA): The MBA provides an interface to various types
     of I/O channels. Traffic to/from the channels goes directly to the L2 cache.
    The microprocessor in the z990 is relatively uncommon compared with other
modern processors because, although it is superscalar, it executes instructions in
```


## PDF page 661

```text
                       CP
                       CP

                                CP
                                CP

                                        CP
                                        CP

                                                  CP
                                                  CP

                                                          CP
                                                          CP

                                                                     CP
                                                                     CP

                                                                            CP
                                                                            CP

                                                                                      CP
                                                                                      CP
         MBA


                                                                               L2
         MBA                                                                  cache
                                                                     L2
                                                                    cache
         MBA                                            SCE
                                           L2
                                          cache
                               L2
                              cache
                                                                               Multichip
                                                                               ceramic
                                   MSC                        MSC               module




           SMI     SMI    SMI     SMI     SMI           SMI    SMI      SMI    SMI    SMI

                     Memory card                                    Memory card


        CP  central processor
        MBA  memory bus adapter
        MSC  main store control
        SCE  system control element
        SMI  synchronous memory interface
        Figure 17.6 IBM z990 Multiprocessor Structure


       strict architectural order. However, it makes up for this by having a shorter pipeline
       and much larger caches and TLBs compared with other processors, along with other
       performance-enhancing features.
              The z990 system comprises one to four books. Each book is a pluggable unit
       containing up to 12 processors with up to 64 GB of memory, I/O adapters, and a sys-
       tem control element (SCE) that connects these other elements. The SCE within
       each book contains a 32-MB L2 cache, which serves as the central coherency point
       for that particular book. Both the L2 cache and the main memory are accessible by
```


## PDF page 662

```text
a processor or I/O adapter within that book or any of the other three books in the
system. The SCE and L2 cache chips also connect with corresponding elements on
the other books in a ring configuration.
      There are a several interesting features in the z990 SMP configuration, which
we discuss in turn:
   • Switched interconnection
   • Shared L2 caches
SWITCHED INTERCONNECTION A single shared bus is a common arrangement
on SMPs for PCs and workstations (Figure 17.5). With this arrangement, the single
bus becomes a bottleneck affecting the scalability (ability to scale to larger sizes)
of the design. The z990 copes with this problem in two ways. First, main memory is
split into multiple cards, each with its own storage controller that can handle
memory accesses at high speeds. The average traffic load to main memory is cut,
because of the independent paths to separate parts of memory. Each book in-
cludes two memory cards, for a total of eight cards across a maximum configura-
tion. Second, the connection from processors (actually from L2 caches) to a single
memory card is not in the form of a shared bus but rather point-to-point links.
Each processor chip has a link to each of the L2 caches on the same book, and
each L2 cache has a link, via the MSC, to each of the two memory cards on the
same book.
       Each L2 cache only connects to the two memory cards on the same book. The
system controller provides links (not shown) to the other books in the configura-
tion, so that all of main memory is accessible by all of the processors.
       Point-to-point links rather than a bus also provides connections to I/O chan-
nels. Each L2 cache on a book connects to each of the MBAs for that book. The
MBAs, in turn, connect to the I/O channels.
SHARED L2 CACHES In a typical two-level cache scheme for an SMP, each proces-
sor has a dedicated L1 cache and a dedicated L2 cache. In recent years, interest in
the concept of a shared L2 cache has been growing. In an earlier version of its main-
frame SMP, known as generation 3 (G3), IBM made use of dedicated L2 caches. In
its later versions (G4, G5, and z900 series), a shared L2 cache is used. Two consider-
ations dictated this change:
  1. In moving from G3 to G4, IBM doubled the speed of the microprocessors. If
     the G3 organization were retained, a significant increase in bus traffic would
     occur. At the same time, it was desired to reuse as many G3 components as pos-
     sible. Without a significant bus upgrade, the BSNs would become a bottleneck.
  2. Analysis of typical mainframe workloads revealed a large degree of sharing of
     instructions and data among processors.
     These considerations led the G4 design team to consider the use of one or
more L2 caches, each of which was shared by multiple processors (each processor
having a dedicated on-chip L1 cache). At first glance, sharing an L2 cache might
seem a bad idea. Access to memory from processors should be slower because the
processors must now contend for access to a single L2 cache. However, if a sufficient
amount of data is in fact shared by multiple processors, then a shared cache can
```


## PDF page 663

```text
       increase throughput rather than retard it. Data that are shared and found in the
       shared cache are obtained more quickly than if they must be obtained over the bus.


 17.3 CACHE COHERENCE AND THE MESI PROTOCOL

       In contemporary multiprocessor systems, it is customary to have one or two levels of
       cache associated with each processor. This organization is essential to achieve rea-
       sonable performance. It does, however, create a problem known as the cache coher-
       ence problem. The essence of the problem is this: Multiple copies of the same data
       can exist in different caches simultaneously, and if processors are allowed to update
       their own copies freely, an inconsistent view of memory can result. In Chapter 4 we
       defined two common write policies:
          • Write back: Write operations are usually made only to the cache. Main mem-
            ory is only updated when the corresponding cache line is flushed from the
            cache.
          • Write through: All write operations are made to main memory as well as to
            the cache, ensuring that main memory is always valid.
             It is clear that a write-back policy can result in inconsistency. If two caches
       contain the same line, and the line is updated in one cache, the other cache will
       unknowingly have an invalid value. Subsequent reads to that invalid line produce
       invalid results. Even with the write-through policy, inconsistency can occur unless
       other caches monitor the memory traffic or receive some direct notification of
       the update.
             In this section, we will briefly survey various approaches to the cache coher-
       ence problem and then focus on the approach that is most widely used: the MESI
       (modified/exclusive/shared/invalid) protocol. A version of this protocol is used on
       both the Pentium 4 and PowerPC implementations.
             For any cache coherence protocol, the objective is to let recently used local
       variables get into the appropriate cache and stay there through numerous reads and
       write, while using the protocol to maintain consistency of shared variables that
       might be in multiple caches at the same time. Cache coherence approaches have
       generally been divided into software and hardware approaches. Some implementa-
       tions adopt a strategy that involves both software and hardware elements. Never-
       theless, the classification into software and hardware approaches is still instructive
       and is commonly used in surveying cache coherence strategies.

       Software Solutions
       Software cache coherence schemes attempt to avoid the need for additional hard-
       ware circuitry and logic by relying on the compiler and operating system to deal
       with the problem. Software approaches are attractive because the overhead of de-
       tecting potential problems is transferred from run time to compile time, and the de-
       sign complexity is transferred from hardware to software. On the other hand,
       compile-time software approaches generally must make conservative decisions,
       leading to inefficient cache utilization.
```


## PDF page 664

```text
      Compiler-based coherence mechanisms perform an analysis on the code to de-
termine which data items may become unsafe for caching, and they mark those
items accordingly. The operating system or hardware then prevents noncacheable
items from being cached.
      The simplest approach is to prevent any shared data variables from being
cached. This is too conservative, because a shared data structure may be exclusively
used during some periods and may be effectively read-only during other periods. It
is only during periods when at least one process may update the variable and at least
one other process may access the variable that cache coherence is an issue.
      More efficient approaches analyze the code to determine safe periods for
shared variables. The compiler then inserts instructions into the generated code to
enforce cache coherence during the critical periods. A number of techniques have
been developed for performing the analysis and for enforcing the results; see
[LILJ93] and [STEN90] for surveys.

Hardware Solutions
Hardware-based solutions are generally referred to as cache coherence protocols.
These solutions provide dynamic recognition at run time of potential inconsistency
conditions. Because the problem is only dealt with when it actually arises, there is
more effective use of caches, leading to improved performance over a software
approach. In addition, these approaches are transparent to the programmer and the
compiler, reducing the software development burden.
     Hardware schemes differ in a number of particulars, including where the state
information about data lines is held, how that information is organized, where coher-
ence is enforced, and the enforcement mechanisms. In general, hardware schemes
can be divided into two categories: directory protocols and snoopy protocols.
DIRECTORY PROTOCOLS Directory protocols collect and maintain information
about where copies of lines reside. Typically, there is a centralized controller that is
part of the main memory controller, and a directory that is stored in main memory.
The directory contains global state information about the contents of the various
local caches. When an individual cache controller makes a request, the centralized
controller checks and issues necessary commands for data transfer between mem-
ory and caches or between caches. It is also responsible for keeping the state infor-
mation up to date; therefore, every local action that can affect the global state of a
line must be reported to the central controller.
       Typically, the controller maintains information about which processors have a
copy of which lines. Before a processor can write to a local copy of a line, it must re-
quest exclusive access to the line from the controller. Before granting this exclusive
access, the controller sends a message to all processors with a cached copy of this
line, forcing each processor to invalidate its copy. After receiving acknowledgments
back from each such processor, the controller grants exclusive access to the request-
ing processor. When another processor tries to read a line that is exclusively granted
to another processor, it will send a miss notification to the controller. The controller
then issues a command to the processor holding that line that requires the processor
to do a write back to main memory. The line may now be shared for reading by the
original processor and the requesting processor.
```


## PDF page 665

```text
            Directory schemes suffer from the drawbacks of a central bottleneck and the
       overhead of communication between the various cache controllers and the central
       controller. However, they are effective in large-scale systems that involve multiple
       buses or some other complex interconnection scheme.
       SNOOPY PROTOCOLS Snoopy protocols distribute the responsibility for maintain-
       ing cache coherence among all of the cache controllers in a multiprocessor. A cache
       must recognize when a line that it holds is shared with other caches. When an update
       action is performed on a shared cache line, it must be announced to all other caches
       by a broadcast mechanism. Each cache controller is able to “snoop” on the network
       to observe these broadcasted notifications, and react accordingly.
             Snoopy protocols are ideally suited to a bus-based multiprocessor, because the
       shared bus provides a simple means for broadcasting and snooping. However, be-
       cause one of the objectives of the use of local caches is to avoid bus accesses, care
       must be taken that the increased bus traffic required for broadcasting and snooping
       does not cancel out the gains from the use of local caches.
             Two basic approaches to the snoopy protocol have been explored: write inval-
       idate and write update (or write broadcast). With a write-invalidate protocol, there
       can be multiple readers but only one writer at a time. Initially, a line may be shared
       among several caches for reading purposes. When one of the caches wants to per-
       form a write to the line, it first issues a notice that invalidates that line in the other
       caches, making the line exclusive to the writing cache. Once the line is exclusive, the
       owning processor can make cheap local writes until some other processor requires
       the same line.
             With a write-update protocol, there can be multiple writers as well as multiple
       readers. When a processor wishes to update a shared line, the word to be updated is
       distributed to all others, and caches containing that line can update it.
             Neither of these two approaches is superior to the other under all circum-
       stances. Performance depends on the number of local caches and the pattern of
       memory reads and writes. Some systems implement adaptive protocols that employ
       both write-invalidate and write-update mechanisms.
             The write-invalidate approach is the most widely used in commercial multi-
       processor systems, such as the Pentium 4 and PowerPC. It marks the state of every
       cache line (using two extra bits in the cache tag) as modified, exclusive, shared, or in-
       valid. For this reason, the write-invalidate protocol is called MESI. In the remainder
       of this section, we will look at its use among local caches across a multiprocessor.
       For simplicity in the presentation, we do not examine the mechanisms involved in
       coordinating among both level 1 and level 2 locally as well as at the same time coor-
       dinating across the distributed multiprocessor. This would not add any new princi-
       ples but would greatly complicate the discussion.

       The MESI Protocol
       To provide cache consistency on an SMP, the data cache often supports a protocol
       known as MESI. For MESI, the data cache includes two status bits per tag, so that
       each line can be in one of four states:
          • Modified: The line in the cache has been modified (different from main memory)
            and is available only in this cache.
```


## PDF page 666

```text
Table 17.1 MESI Cache Line States

                                           M                        E                      S                   I
                                         Modified                Exclusive               Shared             Invalid

 This cache line valid?                      Yes                    Yes                        Yes            No
 The memory copy is Á                    out of date                valid                  valid               —
 Copies exist in other caches?               No                      No                   Maybe             Maybe
 A write to this line Á               does not go to bus      does not go to bus     goes to bus and      goes directly
                                                                                      updates cache          to bus



                • Exclusive: The line in the cache is the same as that in main memory and is not
                  present in any other cache.
                • Shared: The line in the cache is the same as that in main memory and may be
                  present in another cache.
                • Invalid: The line in the cache does not contain valid data.
               Table 17.1 summarizes the meaning of the four states. Figure 17.7 displays a
         state diagram for the MESI protocol. Keep in mind that each line of the cache has

                                                                                                                SHR


      Invalid          RMS                      Shared     RH        Invalid                   SHW             Shared
                   R
                    M
         WM



                       E




                                                                                                                   SHR
                                                                       SHW




                                                                                                     SH
                                                                                                      W
                                                                                     R
                       H




                                                                                   SH
                    W




RH Modified                  WH                Exclusive RH         Modified                                  Exclusive


        WH
          (a) Line in cache at initiating processor                                      (b) Line in snooping cache


                                                                             Dirty line copyback
                          RH     Read hit
                          RMS    Read miss, shared
                          RME    Read miss, exclusive                        Invalidate transaction
                          WH     Write hit
                          WM     Write miss
                          SHR    Snoop hit on read                           Read-with-intent-to-modify
                          SHW    Snoop hit on write or
                                 read-with-intent-to-modify                  Cache line fill


Figure 17.7 MESI State Transition Diagram
```


## PDF page 667

```text
       its own state bits and therefore its own realization of the state diagram. Figure 17.7a
       shows the transitions that occur due to actions initiated by the processor attached to
       this cache. Figure 17.7b shows the transitions that occur due to events that are
       snooped on the common bus. This presentation of separate state diagrams for
       processor-initiated and bus-initiated actions helps to clarify the logic of the MESI
       protocol. At any time a cache line is in a single state. If the next event is from the
       attached processor, then the transition is dictated by Figure 17.7a and if the next
       event is from the bus, the transition is dictated by Figure 17.7b. Let us look at these
       transitions in more detail.
       READ MISS When a read miss occurs in the local cache, the processor initiates a
       memory read to read the line of main memory containing the missing address. The
       processor inserts a signal on the bus that alerts all other processor/cache units to
       snoop the transaction. There are a number of possible outcomes:
           • If one other cache has a clean (unmodified since read from memory) copy of
             the line in the exclusive state, it returns a signal indicating that it shares this
             line. The responding processor then transitions the state of its copy from
             exclusive to shared, and the initiating processor reads the line from main
             memory and transitions the line in its cache from invalid to shared.
           • If one or more caches have a clean copy of the line in the shared state, each of
             them signals that it shares the line. The initiating processor reads the line and
             transitions the line in its cache from invalid to shared.
           • If one other cache has a modified copy of the line, then that cache blocks the
             memory read and provides the line to the requesting cache over the shared
             bus. The responding cache then changes its line from modified to shared.1 The
             line sent to the requesting cache is also received and processed by the memory
             controller, which stores the block in memory.
           • If no other cache has a copy of the line (clean or modified), then no signals are
             returned. The initiating processor reads the line and transitions the line in its
             cache from invalid to exclusive.
       READ HIT When a read hit occurs on a line currently in the local cache, the proces-
       sor simply reads the required item. There is no state change: The state remains modi-
       fied, shared, or exclusive.
       WRITE MISS When a write miss occurs in the local cache, the processor initiates a
       memory read to read the line of main memory containing the missing address. For
       this purpose, the processor issues a signal on the bus that means read-with-intent-to-
       modify (RWITM). When the line is loaded, it is immediately marked modified. With
       respect to other caches, two possible scenarios precede the loading of the line of data.
             First, some other cache may have a modified copy of this line (state = modify).
       In this case, the alerted processor signals the initiating processor that another processor

       1
        In some implementations, the cache with the modified line signals the initiating processor to retry.
       Meanwhile, the processor with the modified copy seizes the bus, writes the modified line back to main
       memory, and transitions the line in its cache from modified to shared. Subsequently, the requesting
       processor tries again and finds that one or more processors have a clean copy of the line in the shared
       state, as described in the preceding point.
```


## PDF page 668

```text
has a modified copy of the line. The initiating processor surrenders the bus and
waits. The other processor gains access to the bus, writes the modified cache line
back to main memory, and transitions the state of the cache line to invalid (because
the initiating processor is going to modify this line). Subsequently, the initiating
processor will again issue a signal to the bus of RWITM and then read the line
from main memory, modify the line in the cache, and mark the line in the modi-
fied state.
       The second scenario is that no other cache has a modified copy of the requested
line. In this case, no signal is returned, and the initiating processor proceeds to read in
the line and modify it. Meanwhile, if one or more caches have a clean copy of the line
in the shared state, each cache invalidates its copy of the line, and if one cache has a
clean copy of the line in the exclusive state, it invalidates its copy of the line.
WRITE HIT When a write hit occurs on a line currently in the local cache, the effect
depends on the current state of that line in the local cache:
   • Shared: Before performing the update, the processor must gain exclusive own-
     ership of the line. The processor signals its intent on the bus. Each processor
     that has a shared copy of the line in its cache transitions the sector from shared
     to invalid. The initiating processor then performs the update and transitions its
     copy of the line from shared to modified.
   • Exclusive: The processor already has exclusive control of this line, and so it
     simply performs the update and transitions its copy of the line from exclusive
     to modified.
   • Modified: The processor already has exclusive control of this line and has the
     line marked as modified, and so it simply performs the update.
L1-L2 CACHE CONSISTENCY We have so far described cache coherency protocols
in terms of the cooperate activity among caches connected to the same bus or other
SMP interconnection facility. Typically, these caches are L2 caches, and each proces-
sor also has an L1 cache that does not connect directly to the bus and that therefore
cannot engage in a snoopy protocol. Thus, some scheme is needed to maintain data
integrity across both levels of cache and across all caches in the SMP configuration.
       The strategy is to extend the MESI protocol (or any cache coherence proto-
col) to the L1 caches. Thus, each line in the L1 cache includes bits to indicate the
state. In essence, the objective is the following: for any line that is present in both an
L2 cache and its corresponding L1 cache, the L1 line state should track the state of
the L2 line. A simple means of doing this is to adopt the write-through policy in the
L1 cache; in this case the write through is to the L2 cache and not to the memory.
The L1 write-through policy forces any modification to an L1 line out to the L2
cache and therefore makes it visible to other L2 caches. The use of the L1 write-
through policy requires that the L1 content must be a subset of the L2 content. This
in turn suggests that the associativity of the L2 cache should be equal to or greater
than that of the L1 associativity. The L1 write-through policy is used in the IBM
S/390 SMP.
       If the L1 cache has a write-back policy, the relationship between the two caches
is more complex. There are several approaches to maintaining coherence. For exam-
ple, the approach used on the Pentium II is described in detail in [SHAN05].
```


## PDF page 669

```text
 17.4 MULTITHREADING AND CHIP MULTIPROCESSORS

       The most important measure of performance for a processor is the rate at which it
       executes instructions. This can be expressed as
                                 MIPS rate = f * IPC
       where f is the processor clock frequency, in MHz, and IPC (instructions per cycle)
       is the average number of instructions executed per cycle. Accordingly, designers
       have pursued the goal of increased performance on two fronts: increasing clock
       frequency and increasing the number of instructions executed or, more properly,
       the number of instructions that complete during a processor cycle. As we have
       seen in earlier chapters, designers have increased IPC by using an instruction
       pipeline and then by using multiple parallel instruction pipelines in a superscalar
       architecture. With pipelined and multiple-pipeline designs, the principal problem is
       to maximize the utilization of each pipeline stage. To improve throughput, design-
       ers have created ever more complex mechanisms, such as executing some instruc-
       tions in a different order from the way they occur in the instruction stream and
       beginning execution of instructions that may never be needed. But as was dis-
       cussed in Section 2.2, this approach may be reaching a limit due to complexity and
       power consumption concerns.
             An alternative approach, which allows for a high degree of instruction-level
       parallelism without increasing circuit complexity or power consumption, is called
       multithreading. In essence, the instruction stream is divided into several smaller
       streams, known as threads, such that the threads can be executed in parallel.
             The variety of specific multithreading designs, realized in both commercial
       systems and experimental systems, is vast. In this section, we give a brief survey of
       the major concepts.


       Implicit and Explicit Multithreading
       The concept of thread used in discussing multithreaded processors may or may not
       be the same as the concept of software threads in a multiprogrammed operating sys-
       tem. It will be useful to define terms briefly:
          • Process: An instance of a program running on a computer. A process embod-
            ies two key characteristics:
            —Resource ownership: A process includes a virtual address space to hold the
               process image; the process image is the collection of program, data, stack,
               and attributes that define the process. From time to time, a process may be
               allocated control or ownership of resources, such as main memory, I/O chan-
               nels, I/O devices, and files.
            —Scheduling/execution: The execution of a process follows an execution path
               (trace) through one or more programs. This execution may be interleaved
               with that of other processes. Thus, a process has an execution state (Run-
               ning, Ready, etc.) and a dispatching priority and is the entity that is sched-
               uled and dispatched by the operating system.
```


## PDF page 670

```text
    • Process switch: An operation that switches the processor from one process to
      another, by saving all the process control data, registers, and other information
      for the first and replacing them with the process information for the second.2
    • Thread: A dispatchable unit of work within a process. It includes a processor
      context (which includes the program counter and stack pointer) and its own
      data area for a stack (to enable subroutine branching). A thread executes se-
      quentially and is interruptible so that the processor can turn to another thread.
    • Thread switch: The act of switching processor control from one thread to an-
      other within the same process. Typically, this type of switch is much less costly
      than a process switch.
      Thus, a thread is concerned with scheduling and execution, whereas a process
is concerned with both scheduling/execution and resource ownership. The multiple
threads within a process share the same resources. This is why a thread switch is
much less time consuming than a process switch. Traditional operating systems, such
as earlier versions of UNIX, did not support threads. Most modern operating sys-
tems, such as Linux, other versions of UNIX, and Windows, do support thread. A
distinction is made between user-level threads, which are visible to the application
program, and kernel-level threads, which are visible only to the operating system.
Both of these may be referred to as explicit threads, defined in software.
      All of the commercial processors and most of the experimental processors so
far have used explicit multithreading. These systems concurrently execute instruc-
tions from different explicit threads, either by interleaving instructions from differ-
ent threads on shared pipelines or by parallel execution on parallel pipelines.
Implicit multithreading refers to the concurrent execution of multiple threads
extracted from a single sequential program. These implicit threads may be defined
either statically by the compiler or dynamically by the hardware. In the remainder
of this section we consider explicit multithreading.

Approaches to Explicit Multithreading
At minimum, a multithreaded processor must provide a separate program counter
for each thread of execution to be executed concurrently. The designs differ in the
amount and type of additional hardware used to support concurrent thread execu-
tion. In general, instruction fetching takes place on a thread basis. The processor
treats each thread separately and may use a number of techniques for optimizing
single-thread execution, including branch prediction, register renaming, and super-
scalar techniques. What is achieved is thread-level parallelism, which may provide
for greatly improved performance when married to instruction-level parallelism.
      Broadly speaking, there are four principal approaches to multithreading:
    • Interleaved multithreading: This is also known as fine-grained multithreading.
      The processor deals with two or more thread contexts at a time, switching
      from one thread to another at each clock cycle. If a thread is blocked because

2
 The term context switch is often found in OS literature and textbooks. Unfortunately, although most of
the literature uses this term to mean what is here called a process switch, other sources use it to mean a
thread switch. To avoid ambiguity, the term is not used in this book.
```


## PDF page 671

```text
             of data dependencies or memory latencies, that thread is skipped and a ready
             thread is executed.
           • Blocked multithreading: This is also known as coarse-grained multithreading.
             The instructions of a thread are executed successively until an event occurs
             that may cause delay, such as a cache miss. This event induces a switch to an-
             other thread. This approach is effective on an in-order processor that would
             stall the pipeline for a delay event such as a cache miss.
           • Simultaneous multithreading (SMT): Instructions are simultaneously issued
             from multiple threads to the execution units of a superscalar processor. This
             combines the wide superscalar instruction issue capability with the use of mul-
             tiple thread contexts.
           • Chip multiprocessing: In this case, the entire processor is replicated on a single
             chip and each processor handles separate threads. The advantage of this
             approach is that the available logic area on a chip is used effectively without
             depending on ever-increasing complexity in pipeline design. This is referred to
             as multicore; we examine this topic separately in Chapter 18.
               For the first two approaches, instructions from different threads are not exe-
       cuted simultaneously. Instead, the processor is able to rapidly switch from one
       thread to another, using a different set of registers and other context information.
       This results in a better utilization of the processor’s execution resources and avoids
       a large penalty due to cache misses and other latency events. The SMT approach in-
       volves true simultaneous execution of instructions from different threads, using
       replicated execution resources. Chip multiprocessing also enables simultaneous ex-
       ecution of instructions from different threads.
               Figure 17.8, based on one in [UNGE02], illustrates some of the possible
       pipeline architectures that involve multithreading and contrasts these with approaches
       that do not use multithreading. Each horizontal row represents the potential issue
       slot or slots for a single execution cycle; that is, the width of each row corresponds
       to the maximum number of instructions that can be issued in a single clock cycle.3
       The vertical dimension represents the time sequence of clock cycles. An empty
       (shaded) slot represents an unused execution slot in one pipeline. A no-op is indi-
       cated by N.
               The first three illustrations in Figure 17.8 show different approaches with a scalar
       (i.e., single-issue) processor:
           • Single-threaded scalar: This is the simple pipeline found in traditional RISC
             and CISC machines, with no multithreading.
           • Interleaved multithreaded scalar: This is the easiest multithreading approach
             to implement. By switching from one thread to another at each clock cycle, the
             pipeline stages can be kept fully occupied, or close to fully occupied. The
             hardware must be capable of switching from one thread context to another
             between cycles.


       3
        Issue slots are the position from which instructions can be issued in a given clock cycle. Recall from
       Chapter 14 that instruction issue is the process of initiating instruction execution in the processor’s func-
       tional units. This occurs when an instruction moves from the decode stage of the pipeline to the first exe-
       cute stage of the pipeline.
```


## PDF page 672

```text
                                             A                         ABCD                                                     ABCD                                      A




                                             A                                  A                                                  A                                A A




                                                                                                                                               Thread switches
                                                                                                              Thread switches
                                             A                                  B                                                  A                                A
                  Cycles

                                                                                C                                                  A
                                                                                D                                                                                   A A A A
                                                                                A                                                  B
                                             A                                  B                                                  B                                A A        A
              (a) Single-threaded                                               (b) Interleaved                                     (c) Blocked                   (d) Superscalar
                     scalar                                                     multithreading                                     multithreading
                                                                                     scalar                                            scalar


  ABCD                                                ABCD                                                                                   A                                 ABCD



                                                                                                         ot
                                                                                          e sl
 A A                                                 A A                            Issu                                                  A A N N                             A A N N
                           Thread switches




                                                                                       Thread switches




                                                                                                                                                                                                 Thread switches
 B B B                                               A A                                                                                  A N N N                             B B B N
                                                                                                                                Latency
 C                                                                                                                               cycle                                        C N N N
 D D D D                                             B B B                                                                                A A A A                             D D D D
 A A                                                 B                                                                                                                        A A N N
 B                                                   C                                                                                    A A A N                             B N N N

                                                  Issue bandwidth
(e) Interleaved                                        (f) Blocked                                                                        (g) VLIW                                 (h) Interleaved
multithreading                                        multithreading                                                                                                               multithreading
  superscalar                                          superscalar                                                                                                                      VLIW


                                   ABCD                                                                                    ABCD                                               ABCD




                            A A N N                                                        A A A A B B B C                                                       A A      B B       C
                                                              Thread switches




                            A A N N                                                        D D D A A A B D                                                       A        B B                D D
                                                                                           D D D A A A B C                                                                B                  D
                            B B B N                                                        B D A A A A B B                                                       A A                C        D D
                            B N N N                                                        C D D A A A A A                                                                B B       C C      D D
                            C N N N                                                        A B B D D D D D                                                       A A      B         C C      D
                                              (i) Blocked                                                      (j) Simultaneous                                        (k) Chip multiprocessor
                                             multithreading                                                     multithreading                                               (multicore)
                                                 VLIW                                                                (SMT)

Figure 17.8 Approaches to Executing Multiple Threads

              • Blocked multithreaded scalar: In this case, a single thread is executed until a
                latency event occurs that would stop the pipeline, at which time the processor
                switches to another thread.
               Figure 17.8c shows a situation in which the time to perform a thread switch is
          one cycle, whereas Figure 17.8b shows that thread switching occurs in zero cycles. In
```


## PDF page 673

```text
       the case of interleaved multithreading, it is assumed that there are no control or
       data dependencies between threads, which simplifies the pipeline design and there-
       fore should allow a thread switch with no delay. However, depending on the specific
       design and implementation, block multithreading may require a clock cycle to per-
       form a thread switch, as illustrated in Figure 17.8. This is true if a fetched instruction
       triggers the thread switch and must be discarded from the pipeline [UNGE03].
             Although interleaved multithreading appears to offer better processor utiliza-
       tion than blocked multithreading, it does so at the sacrifice of single-thread perfor-
       mance. The multiple threads compete for cache resources, which raises the
       probability of a cache miss for a given thread.
             More opportunities for parallel execution are available if the processor can
       issue multiple instructions per cycle. Figures 17.8d through 17.8i illustrate a number
       of variations among processors that have hardware for issuing four instructions per
       cycle. In all these cases, only instructions from a single thread are issued in a single
       cycle. The following alternatives are illustrated:
          • Superscalar: This is the basic superscalar approach with no multithreading.
            Until relatively recently, this was the most powerful approach to providing
            parallelism within a processor. Note that during some cycles, not all of the
            available issue slots are used. During these cycles, less than the maximum
            number of instructions is issued; this is referred to as horizontal loss. During
            other instruction cycles, no issue slots are used; these are cycles when no in-
            structions can be issued; this is referred to as vertical loss.
          • Interleaved multithreading superscalar: During each cycle, as many instruc-
            tions as possible are issued from a single thread. With this technique, potential
            delays due to thread switches are eliminated, as previously discussed. How-
            ever, the number of instructions issued in any given cycle is still limited by de-
            pendencies that exist within any given thread.
          • Blocked multithreaded superscalar: Again, instructions from only one thread
            may be issued during any cycle, and blocked multithreading is used.
          • Very long instruction word (VLIW): A VLIW architecture, such as IA-64,
            places multiple instructions in a single word. Typically, a VLIW is constructed by
            the compiler, which places operations that may be executed in parallel in the
            same word. In a simple VLIW machine (Figure 17.8g), if it is not possible to com-
            pletely fill the word with instructions to be issued in parallel, no-ops are used.
          • Interleaved multithreading VLIW: This approach should provide similar effi-
            ciencies to those provided by interleaved multithreading on a superscalar
            architecture.
          • Blocked multithreaded VLIW: This approach should provide similar efficien-
            cies to those provided by blocked multithreading on a superscalar architecture.
            The final two approaches illustrated in Figure 17.8 enable the parallel, simul-
       taneous execution of multiple threads:
          • Simultaneous multithreading: Figure 17.8i shows a system capable of issuing 8
            instructions at a time. If one thread has a high degree of instruction-level
            parallelism, it may on some cycles be able fill all of the horizontal slots. On
```


## PDF page 674

```text
     other cycles, instructions from two or more threads may be issued. If sufficient
     threads are active, it should usually be possible to issue the maximum number
     of instructions on each cycle, providing a high level of efficiency.
   • Chip multiprocessor (multicore): Figure 17.8k shows a chip containing four
     processors, each of which has a two-issue superscalar processor. Each proces-
     sor is assigned a thread, from which it can issue up to two instructions per
     cycle. We discuss multicore computers in Chapter 18.
      Comparing Figures 17.8j and 17.8k, we see that a chip multiprocessor with the
same instruction issue capability as an SMT cannot achieve the same degree of
instruction-level parallelism. This is because the chip multiprocessor is not able to
hide latencies by issuing instructions from other threads. On the other hand, the chip
multiprocessor should outperform a superscalar processor with the same instruction
issue capability, because the horizontal losses will be greater for the superscalar
processor. In addition, it is possible to use multithreading within each of the proces-
sors on a chip multiprocessor, and this is done on some contemporary machines.

Example Systems
PENTIUM 4 More recent models of the Pentium 4 use a multithreading technique
that the Intel literature refers to as hyperthreading [MARR02]. In essence, the Pen-
tium 4 approach is to use SMT with support for two threads. Thus, the single multi-
threaded processor is logically two processors.
IBM POWER5 The IBM Power5 chip, which is used in high-end PowerPC products,
combines chip multiprocessing with SMT [KALL04]. The chip has two separate
processors, each of which is a multithreaded processor capable of supporting two
threads concurrently using SMT. Interestingly, the designers simulated various alter-
natives and found that having two two-way SMT processors on a single chip pro-
vided superior performance to a single four-way SMT processor. The simulations
showed that additional multithreading beyond the support for two threads might
decrease performance because of cache thrashing, as data from one thread displaces
data needed by another thread.
       Figure 17.9 shows the IBM Power5’s instruction flow diagram. Only a few of
the elements in the processor need to be replicated, with separate elements dedi-
cated to separate threads. Two program counters are used. The processor alternates
fetching instructions, up to eight at a time, between the two threads. All the instruc-
tions are stored in a common instruction cache and share an instruction translation
facility, which does a partial instruction decode. When a conditional branch is en-
countered, the branch prediction facility predicts the direction of the branch and, if
possible, calculates the target address. For predicting the target of a subroutine re-
turn, the processor uses a return stack, one for each thread.
       Instructions then move into two separate instruction buffers. Then, on the
basis of thread priority, a group of instructions is selected and decoded in parallel.
Next, instructions flow through a register-renaming facility in program order. Logi-
cal registers are mapped to physical registers. The Power5 has 120 physical general-
purpose registers and 120 physical floating-point registers. The instructions are then
moved into issue queues. From the issue queues, instructions are issued using
```


## PDF page 675

```text
652




                                                                                                  Dynamic
                                      Branch prediction                                          instruction
                                                                                                  selection
                                                                                        Shared                            Shared
                                               Return       Target                       issue                           execution
          Program                 Branch
                                                stack       cache                       queues                             units
          counter                 history
                                   tables                                                                                 LSU0
                      Alternate                                                                                                                      Data         Data
                                                                                                                          FXU0                    translation     cache
                            Instruction                                                                                   LSU1
                              buffer 0                  Group formation
        Instruction                                                               •        •                   •          FXU1         •            Group         Store
           cache                                       instruction decode         •        •                   •                       •
                                                            dispatch              •        •                   •                       •          completion      queue
                            Instruction                                                                                   FPU0
        Instruction           buffer 1                                                                                    FPU1
        translation
                                            Thread                                                                         BXU
                                            priority                                                                       CRL                         Data       Data
                                                                            Shared-                    Read shared-              Write shared-      translation   cache
                                                                            register                   register files            register files
                                                                            mappers
                                                                                                                                                                   L2
                                                                                                                                                                  cache
                                                          Shared by two threads        Thread 0 resource           Thread 1 resource

      BXU  Branch execution unit and
      CRL  Condition register logical execution unit
      FPU  Floating-point execution unit
      FXU  Fixed-point execution unit
      LSU  Load/store unit
      Figure 17.9 Power5 Instruction Data Flow
```


## PDF page 676

```text
   symmetric multithreading. That is, the processor has a superscalar architecture and
   can issue instructions from one or both threads in parallel. At the end of the
   pipeline, separate thread resources are needed to commit the instructions.


17.5 CLUSTERS

   An important and relatively recent development computer system design is cluster-
   ing. Clustering is an alternative to symmetric multiprocessing as an approach to pro-
   viding high performance and high availability and is particularly attractive for
   server applications. We can define a cluster as a group of interconnected, whole
   computers working together as a unified computing resource that can create the
   illusion of being one machine. The term whole computer means a system that can
   run on its own, apart from the cluster; in the literature, each computer in a cluster is
   typically referred to as a node.
          [BREW97] lists four benefits that can be achieved with clustering. These can
   also be thought of as objectives or design requirements:
      • Absolute scalability: It is possible to create large clusters that far surpass the
        power of even the largest standalone machines. A cluster can have tens, hun-
        dreds, or even thousands of machines, each of which is a multiprocessor.
      • Incremental scalability: A cluster is configured in such a way that it is possible
        to add new systems to the cluster in small increments. Thus, a user can start out
        with a modest system and expand it as needs grow, without having to go
        through a major upgrade in which an existing small system is replaced with a
        larger system.
      • High availability: Because each node in a cluster is a standalone computer, the
        failure of one node does not mean loss of service. In many products, fault tol-
        erance is handled automatically in software.
      • Superior price/performance: By using commodity building blocks, it is possible
        to put together a cluster with equal or greater computing power than a single
        large machine, at much lower cost.

   Cluster Configurations
   In the literature, clusters are classified in a number of different ways. Perhaps the
   simplest classification is based on whether the computers in a cluster share access to
   the same disks. Figure 17.10a shows a two-node cluster in which the only intercon-
   nection is by means of a high-speed link that can be used for message exchange to
   coordinate cluster activity. The link can be a LAN that is shared with other comput-
   ers that are not part of the cluster or the link can be a dedicated interconnection
   facility. In the latter case, one or more of the computers in the cluster will have a link
   to a LAN or WAN so that there is a connection between the server cluster and remote
   client systems. Note that in the figure, each computer is depicted as being a multi-
   processor. This is not necessary but does enhance both performance and availability.
          In the simple classification depicted in Figure 17.10, the other alternative is a
   shared-disk cluster. In this case, there generally is still a message link between
```


## PDF page 677

```text
            P          P                                                      P          P



                                         High-speed message link
          M      I/O        I/O                                             I/O    I/O           M




                                   (a) Standby server with no shared disk


                                        High-speed message link
            P    P         I/O                                               I/O   P         P




          M      I/O        I/O                                             I/O    I/O           M


                                                  RAID




                                              (b) Shared Disk

        Figure 17.10 Cluster Configurations


       nodes. In addition, there is a disk subsystem that is directly linked to multiple com-
       puters within the cluster. In this figure, the common disk subsystem is a RAID sys-
       tem. The use of RAID or some similar redundant disk technology is common in
       clusters so that the high availability achieved by the presence of multiple computers
       is not compromised by a shared disk that is a single point of failure.
              A clearer picture of the range of cluster options can be gained by looking at
       functional alternatives. Table 17.2 provides a useful classification along functional
       lines, which we now discuss.
              A common, older method, known as passive standby, is simply to have one
       computer handle all of the processing load while the other computer remains inac-
       tive, standing by to take over in the event of a failure of the primary. To coordinate
       the machines, the active, or primary, system periodically sends a “heartbeat” mes-
       sage to the standby machine. Should these messages stop arriving, the standby
       assumes that the primary server has failed and puts itself into operation. This ap-
       proach increases availability but does not improve performance. Further, if the only
       information that is exchanged between the two systems is a heartbeat message, and
```


## PDF page 678

```text
Table 17.2 Clustering Methods: Benefits and Limitations

 Clustering Method             Description                     Benefits                  Limitations

 Passive Standby        A secondary server takes        Easy to implement.         High cost because the
                        over in case of primary                                    secondary server is
                        server failure.                                            unavailable for other
                                                                                   processing tasks.
 Active Secondary:      The secondary server is         Reduced cost because       Increased complexity.
                        also used for processing        secondary servers can
                        tasks.                          be used for processing.
   Separate Servers     Separate servers have their     High availability.         High network and server
                        own disks. Data is continu-                                overhead due to copying
                        ously copied from primary                                  operations.
                        to secondary server.
   Servers Connected    Servers are cabled to the       Reduced network and        Usually requires disk
   to Disks             same disks, but each server     server overhead due to     mirroring or RAID
                        owns its disks. If one server   elimination of copying     technology to
                        fails, its disks are taken      operations.                compensate for risk
                        over by the other server.                                  of disk failure.
   Servers Share        Multiple servers                Low network and server     Requires lock manager
   Disks                simultaneously share            overhead. Reduced risk     software. Usually used
                        access to disks.                of downtime caused by      with disk mirroring or
                                                        disk failure.              RAID technology.



         if the two systems do not share common disks, then the standby provides a func-
         tional backup but has no access to the databases managed by the primary.
               The passive standby is generally not referred to as a cluster. The term cluster is
         reserved for multiple interconnected computers that are all actively doing process-
         ing while maintaining the image of a single system to the outside world. The term
         active secondary is often used in referring to this configuration. Three classifications
         of clustering can be identified: separate servers, shared nothing, and shared memory.
               In one approach to clustering, each computer is a separate server with its own
         disks and there are no disks shared between systems (Figure 17.10a). This arrange-
         ment provides high performance as well as high availability. In this case, some type
         of management or scheduling software is needed to assign incoming client requests
         to servers so that the load is balanced and high utilization is achieved. It is desirable
         to have a failover capability, which means that if a computer fails while executing an
         application, another computer in the cluster can pick up and complete the applica-
         tion. For this to happen, data must constantly be copied among systems so that each
         system has access to the current data of the other systems. The overhead of this data
         exchange ensures high availability at the cost of a performance penalty.
               To reduce the communications overhead, most clusters now consist of servers
         connected to common disks (Figure 17.10b). In one variation on this approach, called
         shared nothing, the common disks are partitioned into volumes, and each volume is
         owned by a single computer. If that computer fails, the cluster must be reconfigured
         so that some other computer has ownership of the volumes of the failed computer.
               It is also possible to have multiple computers share the same disks at the same
         time (called the shared disk approach), so that each computer has access to all of the
```


## PDF page 679

```text
       volumes on all of the disks. This approach requires the use of some type of locking
       facility to ensure that data can only be accessed by one computer at a time.

       Operating System Design Issues
       Full exploitation of a cluster hardware configuration requires some enhancements
       to a single-system operating system.
       FAILURE MANAGEMENT How failures are managed by a cluster depends on the
       clustering method used (Table 17.2). In general, two approaches can be taken to
       dealing with failures: highly available clusters and fault-tolerant clusters. A highly
       available cluster offers a high probability that all resources will be in service. If a
       failure occurs, such as a system goes down or a disk volume is lost, then the queries
       in progress are lost. Any lost query, if retried, will be serviced by a different com-
       puter in the cluster. However, the cluster operating system makes no guarantee
       about the state of partially executed transactions. This would need to be handled at
       the application level.
              A fault-tolerant cluster ensures that all resources are always available. This is
       achieved by the use of redundant shared disks and mechanisms for backing out un-
       committed transactions and committing completed transactions.
              The function of switching applications and data resources over from a failed
       system to an alternative system in the cluster is referred to as failover. A related
       function is the restoration of applications and data resources to the original system
       once it has been fixed; this is referred to as failback. Failback can be automated, but
       this is desirable only if the problem is truly fixed and unlikely to recur. If not, auto-
       matic failback can cause subsequently failed resources to bounce back and forth be-
       tween computers, resulting in performance and recovery problems.
       LOAD BALANCING A cluster requires an effective capability for balancing the load
       among available computers. This includes the requirement that the cluster be incre-
       mentally scalable. When a new computer is added to the cluster, the load-balancing
       facility should automatically include this computer in scheduling applications. Mid-
       dleware mechanisms need to recognize that services can appear on different mem-
       bers of the cluster and may migrate from one member to another.
       PARALLELIZING COMPUTATION In some cases, effective use of a cluster requires
       executing software from a single application in parallel. [KAPP00] lists three gen-
       eral approaches to the problem:
          • Parallelizing compiler: A parallelizing compiler determines, at compile time,
            which parts of an application can be executed in parallel. These are then split
            off to be assigned to different computers in the cluster. Performance depends
            on the nature of the problem and how well the compiler is designed. In gen-
            eral, such compilers are difficult to develop.
          • Parallelized application: In this approach, the programmer writes the appli-
            cation from the outset to run on a cluster, and uses message passing to
            move data, as required, between cluster nodes. This places a high burden
            on the programmer but may be the best approach for exploiting clusters
            for some applications.
```


## PDF page 680

```text
   • Parametric computing: This approach can be used if the essence of the appli-
     cation is an algorithm or program that must be executed a large number of
     times, each time with a different set of starting conditions or parameters. A
     good example is a simulation model, which will run a large number of different
     scenarios and then develop statistical summaries of the results. For this ap-
     proach to be effective, parametric processing tools are needed to organize,
     run, and manage the jobs in an effective manner.


Cluster Computer Architecture
Figure 17.11 shows a typical cluster architecture. The individual computers are con-
nected by some high-speed LAN or switch hardware. Each computer is capable of
operating independently. In addition, a middleware layer of software is installed in
each computer to enable cluster operation. The cluster middleware provides a uni-
fied system image to the user, known as a single-system image. The middleware is
also responsible for providing high availability, by means of load balancing and re-
sponding to failures in individual components. [HWAN99] lists the following as de-
sirable cluster middleware services and functions:

   • Single entry point: A user logs onto the cluster rather than to an individual
     computer.
   • Single file hierarchy: The user sees a single hierarchy of file directories under
     the same root directory.
   • Single control point: There is a default workstation used for cluster manage-
     ment and control.
   • Single virtual networking: Any node can access any other point in the cluster,
     even though the actual cluster configuration may consist of multiple intercon-
     nected networks. There is a single virtual network operation.
   • Single memory space: Distributed shared memory enables programs to share
     variables.
   • Single job-management system: Under a cluster job scheduler, a user can sub-
     mit a job without specifying the host computer to execute the job.
   • Single user interface: A common graphic interface supports all users, regard-
     less of the workstation from which they enter the cluster.
   • Single I/O space: Any node can remotely access any I/O peripheral or disk de-
     vice without knowledge of its physical location.
   • Single process space: A uniform process-identification scheme is used. A
     process on any node can create or communicate with any other process on a
     remote node.
   • Checkpointing: This function periodically saves the process state and interme-
     diate computing results, to allow rollback recovery after a failure.
   • Process migration: This function enables load balancing.

     The last four items on the preceding list enhance the availability of the cluster.
The remaining items are concerned with providing a single system image.
```


## PDF page 681

```text
658




                                                                                             Parallel applications

                           Sequential applications                                     Parallel programming environment

                                                               Cluster middleware
                                                  (Single system image and availability infrastructure)


        PC/workstation               PC/workstation                 PC/workstation                  PC/workstation        PC/workstation

          Comm SW                      Comm SW                        Comm SW                         Comm SW               Comm SW
       Net. interface HW            Net. interface HW              Net. interface HW               Net. interface HW   Net. interface HW




                                                           High-speed network/switch
      Figure 17.11 Cluster Computer Architecture [BUYY99a]
```


## PDF page 682

```text
              Ethernet
               switch

               N  100 Gbps

                N  100 Gbps



           10 Gbps
              &
           40 Gbps




                                                           Blade computer

           Figure 17.12 Example 100-Gbps Ethernet Configuration for
           Massive Blade Server Site


     Returning to Figure 17.11, a cluster will also include software tools for en-
abling the efficient execution of programs that are capable of parallel execution.

Blade Servers
A common implementation of the cluster approach is the blade server. A blade
server is a server architecture that houses multiple server modules (“blades”) in a
single chassis. It is widely used in data centers to save space and improve system
management. Either self-standing or rack mounted, the chassis provides the power
supply, and each blade has its own processor, memory, and hard disk.
      An example of the application is shown in Figure 17.12, taken from [NOWE07].
The trend at large data centers, with substantial banks of blade servers, is the deploy-
ment of 10-Gbps ports on individual servers to handle the massive multimedia traffic
provided by these servers. Such arrangements are stressing the on-site Ethernet
switches needed to interconnect large numbers of servers. A 100-Gbps rate provides
the bandwidth required to handle the increased traffic load. The 100-Gbps Ethernet
switches are deployed in switch uplinks inside the data center as well as providing
interbuilding, intercampus, wide area connections for enterprise networks.

Clusters Compared to SMP
Both clusters and symmetric multiprocessors provide a configuration with multiple
processors to support high-demand applications. Both solutions are commercially
available, although SMP schemes have been around far longer.
      The main strength of the SMP approach is that an SMP is easier to manage
and configure than a cluster. The SMP is much closer to the original single-processor
```


## PDF page 683

```text
       model for which nearly all applications are written. The principal change required in
       going from a uniprocessor to an SMP is to the scheduler function. Another benefit
       of the SMP is that it usually takes up less physical space and draws less power than
       a comparable cluster. A final important benefit is that the SMP products are well es-
       tablished and stable.
             Over the long run, however, the advantages of the cluster approach are likely
       to result in clusters dominating the high-performance server market. Clusters are
       far superior to SMPs in terms of incremental and absolute scalability. Clusters are
       also superior in terms of availability, because all components of the system can read-
       ily be made highly redundant.


 17.6 NONUNIFORM MEMORY ACCESS

       In terms of commercial products, the two common approaches to providing a
       multiple-processor system to support applications are SMPs and clusters. For some
       years, another approach, known as nonuniform memory access (NUMA), has been
       the subject of research and commercial NUMA products are now available.
             Before proceeding, we should define some terms often found in the NUMA
       literature.
          • Uniform memory access (UMA): All processors have access to all parts of
            main memory using loads and stores. The memory access time of a processor
            to all regions of memory is the same. The access times experienced by different
            processors are the same. The SMP organization discussed in Sections 17.2 and
            17.3 is UMA.
          • Nonuniform memory access (NUMA): All processors have access to all parts
            of main memory using loads and stores. The memory access time of a proces-
            sor differs depending on which region of main memory is accessed. The last
            statement is true for all processors; however, for different processors, which
            memory regions are slower and which are faster differ.
          • Cache-coherent NUMA (CC-NUMA): A NUMA system in which cache co-
            herence is maintained among the caches of the various processors.
             A NUMA system without cache coherence is more or less equivalent to a cluster.
       The commercial products that have received much attention recently are CC-NUMA
       systems, which are quite distinct from both SMPs and clusters. Usually, but unfortu-
       nately not always, such systems are in fact referred to in the commercial literature as
       CC-NUMA systems. This section is concerned only with CC-NUMA systems.

       Motivation
       With an SMP system, there is a practical limit to the number of processors that can
       be used. An effective cache scheme reduces the bus traffic between any one proces-
       sor and main memory. As the number of processors increases, this bus traffic also in-
       creases. Also, the bus is used to exchange cache-coherence signals, further adding to
       the burden. At some point, the bus becomes a performance bottleneck. Perfor-
       mance degradation seems to limit the number of processors in an SMP configuration
```


## PDF page 684

```text
to somewhere between 16 and 64 processors. For example, Silicon Graphics’ Power
Challenge SMP is limited to 64 R10000 processors in a single system; beyond this
number performance degrades substantially.
      The processor limit in an SMP is one of the driving motivations behind the de-
velopment of cluster systems. However, with a cluster, each node has its own private
main memory; applications do not see a large global memory. In effect, coherency is
maintained in software rather than hardware. This memory granularity affects perfor-
mance and, to achieve maximum performance, software must be tailored to this envi-
ronment. One approach to achieving large-scale multiprocessing while retaining the
flavor of SMP is NUMA. For example, the Silicon Graphics Origin NUMA system is
designed to support up to 1024 MIPS R10000 processors [WHIT97] and the Sequent
NUMA-Q system is designed to support up to 252 Pentium II processors [LOVE96].
      The objective with NUMA is to maintain a transparent system wide memory
while permitting multiple multiprocessor nodes, each with its own bus or other
internal interconnect system.


Organization
Figure 17.13 depicts a typical CC-NUMA organization. There are multiple indepen-
dent nodes, each of which is, in effect, an SMP organization. Thus, each node con-
tains multiple processors, each with its own L1 and L2 caches, plus main memory.
The node is the basic building block of the overall CC-NUMA organization. For
example, each Silicon Graphics Origin node includes two MIPS R10000 processors;
each Sequent NUMA-Q node includes four Pentium II processors. The nodes are
interconnected by means of some communications facility, which could be a switch-
ing mechanism, a ring, or some other networking facility.
      Each node in the CC-NUMA system includes some main memory. From the
point of view of the processors, however, there is only a single addressable memory,
with each location having a unique system wide address. When a processor initiates
a memory access, if the requested memory location is not in that processor’s cache,
then the L2 cache initiates a fetch operation. If the desired line is in the local portion
of the main memory, the line is fetched across the local bus. If the desired line is in a
remote portion of the main memory, then an automatic request is sent out to fetch
that line across the interconnection network, deliver it to the local bus, and then
deliver it to the requesting cache on that bus. All of this activity is automatic and
transparent to the processor and its cache.
      In this configuration, cache coherence is a central concern. Although imple-
mentations differ as to details, in general terms we can say that each node must
maintain some sort of directory that gives it an indication of the location of various
portions of memory and also cache status information. To see how this scheme
works, we give an example taken from [PFIS98]. Suppose that processor 3 on node
2 (P2-3) requests a memory location 798, which is in the memory of node 1. The fol-
lowing sequence occurs:
  1. P2-3 issues a read request on the snoopy bus of node 2 for location 798.
  2. The directory on node 2 sees the request and recognizes that the location is in
     node 1.
```


## PDF page 685

```text
             Processor                     Processor
                1-1                          1-m
                L1 Cache                      L1 Cache


              L2 Cache                      L2 Cache        Directory




                                                         I/O
                          Main
                         Memory 1




                                                         Processor            Processor
                                                            2-1                 2-m
                                                           L1 Cache             L1 Cache

                           Interconnect
                             Network                      L2 Cache            L2 Cache       Directory




                                                                        I/O
                                                                                          Main
                                                                                         Memory 2
            Processor                     Processor
               N-1                          N-m
              L1 Cache                      L1 Cache


             L2 Cache                     L2 Cache              I/O




                                                  Directory
                          Main
                        memory N


           Figure 17.13 CC-NUMA Organization


         3. Node 2’s directory sends a request to node 1, which is picked up by node 1’s
            directory.
         4. Node 1’s directory, acting as a surrogate of P2-3, requests the contents of 798,
            as if it were a processor.
         5. Node 1’s main memory responds by putting the requested data on the bus.
         6. Node 1’s directory picks up the data from the bus.
         7. The value is transferred back to node 2’s directory.
         8. Node 2’s directory places the data back on node 2’s bus, acting as a surrogate
            for the memory that originally held it.
         9. The value is picked up and placed in P2-3’s cache and delivered to P2-3.
```


## PDF page 686

```text
      The preceding sequence explains how data are read from a remote memory
using hardware mechanisms that make the transaction transparent to the processor.
On top of these mechanisms, some form of cache coherence protocol is needed. Var-
ious systems differ on exactly how this is done. We make only a few general remarks
here. First, as part of the preceding sequence, node 1’s directory keeps a record that
some remote cache has a copy of the line containing location 798. Then, there needs
to be a cooperative protocol to take care of modifications. For example, if a modifi-
cation is done in a cache, this fact can be broadcast to other nodes. Each node’s di-
rectory that receives such a broadcast can then determine if any local cache has that
line and, if so, cause it to be purged. If the actual memory location is at the node re-
ceiving the broadcast notification, then that node’s directory needs to maintain an
entry indicating that that line of memory is invalid and remains so until a write back
occurs. If another processor (local or remote) requests the invalid line, then the local
directory must force a write back to update memory before providing the data.


NUMA Pros and Cons
The main advantage of a CC-NUMA system is that it can deliver effective perfor-
mance at higher levels of parallelism than SMP, without requiring major software
changes. With multiple NUMA nodes, the bus traffic on any individual node is lim-
ited to a demand that the bus can handle. However, if many of the memory accesses
are to remote nodes, performance begins to break down. There is reason to believe
that this performance breakdown can be avoided. First, the use of L1 and L2 caches
is designed to minimize all memory accesses, including remote ones. If much of the
software has good temporal locality, then remote memory accesses should not be
excessive. Second, if the software has good spatial locality, and if virtual memory is
in use, then the data needed for an application will reside on a limited number of
frequently used pages that can be initially loaded into the memory local to the run-
ning application. The Sequent designers report that such spatial locality does appear
in representative applications [LOVE96]. Finally, the virtual memory scheme can be
enhanced by including in the operating system a page migration mechanism that
will move a virtual memory page to a node that is frequently using it; the Silicon
Graphics designers report success with this approach [WHIT97].
      Even if the performance breakdown due to remote access is addressed, there
are two other disadvantages for the CC-NUMA approach. Two in particular are dis-
cussed in detail in [PFIS98]. First, a CC-NUMA does not transparently look like an
SMP; software changes will be required to move an operating system and applica-
tions from an SMP to a CC-NUMA system. These include page allocation, already
mentioned, process allocation, and load balancing by the operating system. A
second concern is that of availability. This is a rather complex issue and depends
on the exact implementation of the CC-NUMA system; the interested reader is
referred to [PFIS98].




                                                          Vector Processor Simulator
```


## PDF page 687

```text
 17.7 VECTOR COMPUTATION

       Although the performance of mainframe general-purpose computers continues to
       improve relentlessly, there continue to be applications that are beyond the reach of
       the contemporary mainframe. There is a need for computers to solve mathematical
       problems of physical processes, such as occur in disciplines including aerodynamics,
       seismology, meteorology, and atomic, nuclear, and plasma physics.
             Typically, these problems are characterized by the need for high precision and
       a program that repetitively performs floating-point arithmetic operations on
       large arrays of numbers. Most of these problems fall into the category known as
       continuous-field simulation. In essence, a physical situation can be described by a
       surface or region in three dimensions (e.g., the flow of air adjacent to the surface of
       a rocket). This surface is approximated by a grid of points. A set of differential equa-
       tions defines the physical behavior of the surface at each point. The equations are
       represented as an array of values and coefficients, and the solution involves re-
       peated arithmetic operations on the arrays of data.
             Supercomputers were developed to handle these types of problems. These ma-
       chines are typically capable of billions of floating-point operations per second. In
       contrast to mainframes, which are designed for multiprogramming and intensive I/O,
       the supercomputer is optimized for the type of numerical calculation just described.
             The supercomputer has limited use and, because of its price tag, a limited mar-
       ket. Comparatively few of these machines are operational, mostly at research
       centers and some government agencies with scientific or engineering functions. As
       with other areas of computer technology, there is a constant demand to increase the
       performance of the supercomputer. Thus, the technology and performance of the
       supercomputer continues to evolve.
             There is another type of system that has been designed to address the need for
       vector computation, referred to as the array processor. Although a supercomputer is
       optimized for vector computation, it is a general-purpose computer, capable of han-
       dling scalar processing and general data processing tasks. Array processors do not
       include scalar processing; they are configured as peripheral devices by both main-
       frame and minicomputer users to run the vectorized portions of programs.

       Approaches to Vector Computation
       The key to the design of a supercomputer or array processor is to recognize that the
       main task is to perform arithmetic operations on arrays or vectors of floating-point
       numbers. In a general-purpose computer, this will require iteration through each
       element of the array. For example, consider two vectors (one-dimensional arrays) of
       numbers, A and B. We would like to add these and place the result in C. In the ex-
       ample of Figure 17.14, this requires six separate additions. How could we speed up
       this computation? The answer is to introduce some form of parallelism.
             Several approaches have been taken to achieving parallelism in vector computa-
       tion.We illustrate this with an example. Consider the vector multiplication C = A * B,
       where A, B, and C are N * N matrices.The formula for each element of C is
                                            N
                                     ci,j = a ai,k * bk,j
                                           k=1
```


## PDF page 688

```text
                          1.5      2.0                    3.5
                          7.1     39.7                   46.8
                          6.9   1000.003              1006.093
                                                
                        100.5      11                   111.5
                           0      21.1                   21.1
                         59.7     19.7                   79.4
                             A          B                C

                 Figure 17.14 Example of Vector Addition

where A, B, and C have elements ai,j, bi,j, and ci,j, respectively. Figure 17.15a
shows a FORTRAN program for this computation that can be run on an ordi-
nary scalar processor.
      One approach to improving performance can be referred to as vector process-
ing. This assumes that it is possible to operate on a one-dimensional vector of data.
Figure 17.15b is a FORTRAN program with a new form of instruction that allows

                      DO 100 I  1, N
                      DO 100 J  1, N
                      C(I, J)  0.0
                      DO 100 K  1, N
                      C(I, J)  C(I, J)  A(I, K)  B(K, J)
               100    CONTINUE
                                  (a) Scalar processing

                      DO 100 I  1, N
                      C(I, J)  0.0 (J  1, N)
                      DO 100 K  1, N
                      C(I, J)  C(I, J)  A(I, K)  B(K, J) (J  1, N)
               100    CONTINUE
                                 (b) Vector processing

                      DO 50 J  1, N  1
                      FORK 100
               50     CONTINUE
                      JN
               100    DO 200 I  1, N
                      C(I, J)  0.0
                      DO 200 K  1, N
                      C(I, J)  C(I, J)  A(I, K)  B(K, J)
               200    CONTINUE
                                 (c) Parallel processing
              Figure 17.15   Matrix Multiplication (C = A * B)
```


## PDF page 689

```text
       vector computation to be specified. The notation (J = 1, N) indicates that opera-
       tions on all indices J in the given interval are to be carried out as a single operation.
       How this can be achieved is addressed shortly.
              The program in Figure 17.15b indicates that all the elements of the ith row are
       to be computed in parallel. Each element in the row is a summation, and the sum-
       mations (across K) are done serially rather than in parallel. Even so, only N2 vector
       multiplications are required for this algorithm as compared with N3 scalar multipli-
       cations for the scalar algorithm.
              Another approach, parallel processing, is illustrated in Figure 17.15c. This ap-
       proach assumes that we have N independent processors that can function in paral-
       lel. To utilize processors effectively, we must somehow parcel out the computation
       to the various processors. Two primitives are used. The primitive FORK n causes an
       independent process to be started at location n. In the meantime, the original
       process continues execution at the instruction immediately following the FORK.
       Every execution of a FORK spawns a new process. The JOIN instruction is essen-
       tially the inverse of the FORK. The statement JOIN N causes N independent
       processes to be merged into one that continues execution at the instruction follow-
       ing the JOIN. The operating system must coordinate this merger, and so the execu-
       tion does not continue until all N processes have reached the JOIN instruction.
              The program in Figure 17.15c is written to mimic the behavior of the vector-
       processing program. In the parallel processing program, each column of C is com-
       puted by a separate process. Thus, the elements in a given row of C are computed
       in parallel.
              The preceding discussion describes approaches to vector computation in logi-
       cal or architectural terms. Let us turn now to a consideration of types of processor
       organization that can be used to implement these approaches. A wide variety of
       organizations have been and are being pursued. Three main categories stand out:

          • Pipelined ALU
          • Parallel ALUs
          • Parallel processors

              Figure 17.16 illustrates the first two of these approaches. We have already dis-
       cussed pipelining in Chapter 12. Here the concept is extended to the operation of
       the ALU. Because floating-point operations are rather complex, there is opportu-
       nity for decomposing a floating-point operation into stages, so that different stages
       can operate on different sets of data concurrently. This is illustrated in Figure 17.17a.
       Floating-point addition is broken up into four stages (see Figure 9.22): compare,
       shift, add, and normalize. A vector of numbers is presented sequentially to the first
       stage. As the processing proceeds, four different sets of numbers will be operated on
       concurrently in the pipeline.
              It should be clear that this organization is suitable for vector processing. To see
       this, consider the instruction pipelining described in Chapter 12. The processor goes
       through a repetitive cycle of fetching and processing instructions. In the absence of
       branches, the processor is continuously fetching instructions from sequential loca-
       tions. Consequently, the pipeline is kept full and a savings in time is achieved. Simi-
       larly, a pipelined ALU will save time only if it is fed a stream of data from sequential
```


## PDF page 690

```text
                                 Input
                                registers                Pipelined ALU




            Memory               Output
                                 register




                                     (a) Pipelined ALU


                                 Input                       ALU
                                registers


                                                             ALU



                                                             ALU

            Memory               Output
                                 register




                                     (b) Parallel ALUs

          Figure 17.16   Approaches to Vector Computation



locations. A single, isolated floating-point operation is not speeded up by a pipeline.
The speedup is achieved when a vector of operands is presented to the ALU. The
control unit cycles the data through the ALU until the entire vector is processed.
      The pipeline operation can be further enhanced if the vector elements are
available in registers rather than from main memory. This is in fact suggested by
Figure 17.16a. The elements of each vector operand are loaded as a block into a vec-
tor register, which is simply a large bank of identical registers. The result is also
placed in a vector register. Thus, most operations involve only the use of registers,
and only load and store operations and the beginning and end of a vector operation
require access to memory.
      The mechanism illustrated in Figure 17.17 could be referred to as pipelining
within an operation. That is, we have a single arithmetic operation (e.g., C = A + B)
that is to be applied to vector operands, and pipelining allows multiple vector ele-
ments to be processed in parallel. This mechanism can be augmented with pipelining
across operations. In this latter case, there is a sequence of arithmetic vector opera-
tions, and instruction pipelining is used to speed up processing. One approach to
```


## PDF page 691

```text
                              C                  S             A                     N
              xi        Compare                Shift           Add
              yi        exponent            significand    significands           Normalize          zi




                                                                   xi
                                                                   yi     C   S    A N        zi

                   xi                                          xi1
                   yi     C       S   A N   zi                            C   S    A N        zi1
                                                               yi1
                                                               xi2
                                                               yi2       C   S    A N        zi2

              x1, y1      C S A N        z1                    xi3
                                                               yi3       C   S    A N        zi3
                  x2, y2      C S A N       z2
                      x3, y3      C S A N      z3
                          x4, y4     C S A N      z4
                              x5, y5   C S A N       z5
                                                          x1, y1       C S A N   z1
                        (a) Pipelined ALU                 x2, y2                 z2
                                                                       C S A N
                                                          x3, y3       C S A N   z3
                                                          x4, y4       C S A N   z4
                                                              x5, y5     C S A N    z5
                                                              x6, y6     C S A N    z6
                                                              x7, y7     C S A N    z7
                                                              x8, y8     C S A N    z8
                                                                  x9, y9   C S A N     z9
                                                                x10, y10   C S A N     z10
                                                                x11, y11   C S A N     z11
                                                                x12, y12   C S A N     z12

                                                                    (b) Four parallel ALUs
              Figure 17.17 Pipelined Processing of Floating-Point Operations



       this, referred to as chaining, is found on the Cray supercomputers. The basic rule for
       chaining is this: A vector operation may start as soon as the first element of the
       operand vector(s) is available and the functional unit (e.g., add, subtract, multiply,
       divide) is free. Essentially, chaining causes results issuing from one functional unit to
       be fed immediately into another functional unit and so on. If vector registers are
       used, intermediate results do not have to be stored into memory and can be used
       even before the vector operation that created them runs to completion.
              For example, when computing C = (s * A) + B, where A, B, and C are vec-
       tors and s is a scalar, the Cray may execute three instructions at once. Elements
       fetched for a load immediately enter a pipelined multiplier, the products are sent to
       a pipelined adder, and the sums are placed in a vector register as soon as the adder
       completes them:
         1. Vector load                 A S Vector Register (VR1)
         2. Vector load                 B S VR2
```


## PDF page 692

```text
  3. Vector multiply           s * VR1 S VR3
  4. Vector add                VR3 + VR2 S VR4
  5. Vector store              VR4 S C
Instructions 2 and 3 can be chained (pipelined) because they involve different mem-
ory locations and registers. Instruction 4 needs the results of instructions 2 and 3, but
it can be chained with them as well. As soon as the first elements of vector registers
2 and 3 are available, the operation in instruction 4 can begin.
       Another way to achieve vector processing is by the use of multiple ALUs in a
single processor, under the control of a single control unit. In this case, the control
unit routes data to ALUs so that they can function in parallel. It is also possible to
use pipelining on each of the parallel ALUs. This is illustrated in Figure 17.17b. The
example shows a case in which four ALUs operate in parallel.
       As with pipelined organization, a parallel ALU organization is suitable for
vector processing. The control unit routes vector elements to ALUs in a round-robin
fashion until all elements are processed. This type of organization is more complex
than a single-ALU CPI.
       Finally, vector processing can be achieved by using multiple parallel proces-
sors. In this case, it is necessary to break the task up into multiple processes to be
executed in parallel. This organization is effective only if the software and hardware
for effective coordination of parallel processors is available.
       We can expand our taxonomy of Section 17.1 to reflect these new structures, as
shown in Figure 17.18. Computer organizations can be distinguished by the pres-
ence of one or more control units. Multiple control units imply multiple processors.
Following our previous discussion, if the multiple processors can function coopera-
tively on a given task, they are termed parallel processors.
       The reader should be aware of some unfortunate terminology likely to be en-
countered in the literature. The term vector processor is often equated with a
pipelined ALU organization, although a parallel ALU organization is also designed
for vector processing, and, as we have discussed, a parallel processor organization
may also be designed for vector processing. Array processing is sometimes used to
refer to a parallel ALU, although, again, any of the three organizations is optimized
for the processing of arrays. To make matters worse, array processor usually refers to
an auxiliary processor attached to a general-purpose processor and used to perform
vector computation. An array processor may use either the pipelined or parallel
ALU approach.
       At present, the pipelined ALU organization dominates the marketplace.
Pipelined systems are less complex than the other two approaches. Their control


                Single control unit                               Multiple control unit




 Uniprocessor    Pipelined ALU        Parallel ALUs      Multiprocessor         Parallel processors
 Figure 17.18 A Taxonomy of Computer Organizations
```


## PDF page 693

```text
       unit and operating system design are well developed to achieve efficient resource
       allocation and high performance. The remainder of this section is devoted to a more
       detailed examination of this approach, using a specific example.

       IBM 3090 Vector Facility
       A good example of a pipelined ALU organization for vector processing is the vector
       facility developed for the IBM 370 architecture and implemented on the high-end
       3090 series [PADE88, TUCK87]. This facility is an optional add-on to the basic sys-
       tem but is highly integrated with it. It resembles vector facilities found on super-
       computers, such as the Cray family.
              The IBM facility makes use of a number of vector registers. Each register is ac-
       tually a bank of scalar registers. To compute the vector sum C = A + B, the vectors
       A and B are loaded into two vector registers.The data from these registers are passed
       through the ALU as fast as possible, and the results are stored in a third vector regis-
       ter. The computation overlap, and the loading of the input data into the registers in a
       block, results in a significant speeding up over an ordinary ALU operation.
       ORGANIZATION The IBM vector architecture, and similar pipelined vector ALUs,
       provides increased performance over loops of scalar arithmetic instructions in
       three ways:
          • The fixed and predetermined structure of vector data permits housekeeping
            instructions inside the loop to be replaced by faster internal (hardware or mi-
            crocoded) machine operations.
          • Data-access and arithmetic operations on several successive vector elements
            can proceed concurrently by overlapping such operations in a pipelined design
            or by performing multiple-element operations in parallel.
          • The use of vector registers for intermediate results avoids additional stor-
            age reference.
             Figure 17.19 shows the general organization of the vector facility. Although the
       vector facility is seen to be a physically separate add-on to the processor, its architec-
       ture is an extension of the System/370 architecture and is compatible with it. The vec-
       tor facility is integrated into the System/370 architecture in the following ways:
          • Existing System/370 instructions are used for all scalar operations.
          • Arithmetic operations on individual vector elements produce exactly the same
            result as do corresponding System/370 scalar instructions. For example, one
            design decision concerned the definition of the result in a floating-point
            DIVIDE operation. Should the result be exact, as it is for scalar floating-point
            division, or should an approximation be allowed that would permit higher-
            speed implementation but could sometimes introduce an error in one or more
            low-order bit positions? The decision was made to uphold complete compati-
            bility with the System/370 architecture at the expense of a minor performance
            degradation.
          • Vector instructions are interruptible, and their execution can be resumed from
            the point of interruption after appropriate action has been taken, in a manner
            compatible with the System/370 program-interruption scheme.
```


## PDF page 694

```text
                           Main memory



                              Cache
                                                Vector elements

                                  Instruction
                                    decoder
                                                  Vector instructions

                          Scalar                           Vector
                         processor                        processor



                          Scalar        Scalar values      Vector
                         processor                        processor

                           3090                           Optional
                           CPU
                    Figure 17.19 IBM 3090 with Vector Facility


   • Arithmetic exceptions are the same as, or extensions of, exceptions for the
     scalar arithmetic instructions of the System/370, and similar fix-up routines
     can be used. To accommodate this, a vector interruption index is employed
     that indicates the location in a vector register that is affected by an exception
     (e.g., overflow). Thus, when execution of the vector instruction resumes, the
     proper place in a vector register is accessed.
   • Vector data reside in virtual storage, with page faults being handled in a stan-
     dard manner.
     This level of integration provides a number of benefits. Existing operating sys-
tems can support the vector facility with minor extensions. Existing application pro-
grams, language compilers, and other software can be run unchanged. Software that
could take advantage of the vector facility can be modified as desired.
REGISTERS A key issue in the design of a vector facility is whether operands are
located in registers or memory. The IBM organization is referred to as register to
register, because the vector operands, both input and output, can be staged in vec-
tor registers. This approach is also used on the Cray supercomputer. An alterna-
tive approach, used on Control Data machines, is to obtain operands directly
from memory. The main disadvantage of the use of vector registers is that the
programmer or compiler must take them into account for good performance. For
example, suppose that the length of the vector registers is K and the length of the
vectors to be processed is N 7 K. In this case, a vector loop must be performed,
in which the operation is performed on K elements at a time and the loop is re-
peated N/K times. The main advantage of the vector register approach is that the
operation is decoupled from slower main memory and instead takes place pri-
marily with registers.
```


## PDF page 695

```text
            FORTRAN ROUTINE:

                   DO 100 J  1, 50
                   CR(J)  AR(J) * BR(J)  AI(J) * BI(J)
            100    CI(J)  AR(J) * BI(J)  AI(J) * BR(J)


                        Operation                   Cycles                Operation                   Cycles

             AR(J) * BR(J)     T1(J)                  3        AR(J)            V1(J)                   1
             AI(J) * BI(J)     T2(J)                  3        BR(J)            V2(J)                   1
             T1(J)  T2(J)     CR(J)                  3        V1(J) * V2(J)    V3(J)                   1
             AR(J) * BI(J)     T3(J)                  3        AI(J)            V4(J)                   1
             AI(J) * BR(J)     T4(J)                  3        BI(J)            V5(J)                   1
             T3(J)  T4(J)     CI(J)                  3                                                 1
                                                               V4(J) * V5(J)    V6(J)
                                                                                                        1
                                                               V3(J)  V6(J)    V7(J)                   1
             TOTAL                                   18        V7(J)            CR(J)                   1
                                                               V1(J) * V5(J)    V8(J)                   1
                          (a) Storage to storage               V4(J) * V2(J)    V9(J)                   1
                                                               V8(J)  V9(J)    V0(J)                   1
                        Operation                   Cycles     V0(J)            CI(J)

             AR(J)             V1(J)                  1        TOTAL                                   12
             V1(J) * BR(J)     V2(J)                  1
                                                      1                    (b) Register to register
             AI(J)             V3(J)
             V3(J) * BI(J)     V4(J)                  1
                                                      1                   Operation                   Cycles
             V2(J)  V4(J)     V5(J)
             V5(J)             CR(J)                  1
                                                      1        AR(J)                     V1(J)          1
             V1(J) * BI(J)     V6(J)                  1                                                 1
                                                               V1(J) * BR(J)             V2(J)
             V4(J) * BR(J)     V7(J)                  1                                                 1
                                                               AI(J)                     V3(J)
             V6(J)  V7(J)     V8(J)                  1                                                 1
                                                               V2(J)  V3(J) * BI(J)     V2(J)
             V8(J)             CI(J)                                                                    1
                                                               V2(J)                     CR(J)
                                                               V1(J) * BI(J)             V4(J)          1
             TOTAL                                   10                                                 1
                                                               V4(J)  V3(J) * BR(J)     V5(J)          1
                          (c) Storage to register              V5(J)                     CI(J)

             Vi  Vector registers                             TOTAL                                    8
             AR, BR, AI, BI  Operands in memory
             Ti  Temporary locations in memory                           (d) Compound instruction
            Figure 17.20 Alternative Programs for Vector Calculation


             The speedup that can be achieved using registers is demonstrated in Figure
       17.20. The FORTRAN routine multiplies vector A by vector B to produce vector
       C, where each vector has a real part (AR, BR, CR) and an imaginary part (AI, BI,
       CI). The 3090 can perform one main-storage access per processor, or clock, cycle
       (either read or write); has registers that can sustain two accesses for reading and
       one for writing per cycle; and produces one result per cycle in its arithmetic unit.
       Let us assume the use of instructions that can specify two source operands and a
       result.4 Part a of the figure shows that, with memory-to-memory instructions, each
       iteration of the computation requires a total of 18 cycles. With a pure register-to-


       4
        For the 370/390 architecture, the only three-operand instructions (register and storage instructions, RS)
       specify two operands in registers and one in memory. In part a of the example, we assume the existence
       of three-operand instructions in which all operands are in main memory. This is done for purposes of
       comparison and, in fact, such an instruction format could have been chosen for the vector architecture.
```


## PDF page 696

```text
                                                                                     14 (0)            15 (0)

                                                                            12 (0)            13 (0)

                                                                   10 (0)            11 (0)
                        Vector                                                                                              Vector
                       registers                          8 (0)              9 (0)                                          mask
                                                                                                                           register

                                                 6 (0)              7 (0)                                                     0

                                                                                                                              1
                                       4 (0)               5 (0)
                                                                                                                              2




                                                                                                                128 bits
                               2 (0)             3 (0)

                      0 (0)              1 (0)

                      0 (1)              1 (1)
      128 elements




                      0 (2)              1 (2)                                                                              Z1




                     0 (127)
                     32 bits
                               64 bits


                                                         Vector-status register


                                                         Vector-activity count

     Figure 17.21 Registers for the IBM 3090 Vector Facility


register architecture (part b), this time is reduced to 12 cycles. Of course, with
register-to-register operation, the vector quantities must be loaded into the vec-
tor registers prior to computation and stored in memory afterward. For large vec-
tors, this fixed penalty is relatively small. Figure 17.20c shows that the ability to
specify both storage and register operands in one instruction further reduces the
time to 10 cycles per iteration. This latter type of instruction is included in the
vector architecture.5
       Figure 17.21 illustrates the registers that are part of the IBM 3090 vector facil-
ity. There are sixteen 32-bit vector registers. The vector registers can also be coupled
to form eight 64-bit vector registers. Any register element can hold an integer or
floating-point value. Thus, the vector registers may be used for 32-bit and 64-bit
integer values, and 32-bit and 64-bit floating-point values.


5
 Compound instructions, discussed subsequently, afford a further reduction.
```


## PDF page 697

```text
              The architecture specifies that each register contains from 8 to 512 scalar
       elements. The choice of actual length involves a design trade-off. The time to do a
       vector operation consists essentially of the overhead for pipeline startup and reg-
       ister filling plus one cycle per vector element. Thus, the use of a large number of
       register elements reduces the relative startup time for a computation. However,
       this efficiency must be balanced against the added time required for saving and
       restoring vector registers on a process switch and the practical cost and space lim-
       its. These considerations led to the use of 128 elements per register in the current
       3090 implementation.
              Three additional registers are needed by the vector facility. The vector-mask
       register contains mask bits that may be used to select which elements in the vector
       registers are to be processed for a particular operation. The vector-status register
       contains control fields, such as the vector count, that determine how many elements
       in the vector registers are to be processed. The vector-activity count keeps track of
       the time spent executing vector instructions.

       COMPOUND INSTRUCTIONS As was discussed previously, instruction execution
       can be overlapped using chaining to improve performance. The designers of the
       IBM vector facility chose not to include this capability for several reasons. The Sys-
       tem/370 architecture would have to be extended to handle complex interruptions
       (including their effect on virtual memory management), and corresponding
       changes would be needed in the software. A more basic issue was the cost of in-
       cluding the additional controls and register access paths in the vector facility for
       generalized chaining.
             Instead, three operations are provided that combine into one instruction (one
       opcode) the most common sequences in vector computation, namely multiplication
       followed by addition, subtraction, or summation. The storage-to-register MULTIPLY-
       AND-ADD instruction, for example, fetches a vector from storage, multiplies it by
       a vector from a register, and adds the product to a third vector in a register. By use
       of the compound instructions MULTIPLY-AND-ADD and MULTIPLY-AND-
       SUBTRACT in the example of Figure 17.20, the total time for the iteration is
       reduced from 10 to 8 cycles.
             Unlike chaining, compound instructions do not require the use of additional
       registers for temporary storage of intermediate results, and they require one less
       register access. For example, consider the following chain:
                                  A S VR1
                                  VR1 + VR2 S VR1
       In this case, two stores to the vector register VR1 are required. In the IBM architec-
       ture there is a storage-to-register ADD instruction. With this instruction, only the
       sum is placed in VR1. The compound instruction also avoids the need to reflect in
       the machine-state description the concurrent execution of a number of instructions,
       which simplifies status saving and restoring by the operating system and the han-
       dling of interrupts.

       THE INSTRUCTION SET Table 17.3 summarizes the arithmetic and logical opera-
       tions that are defined for the vector architecture. In addition, there are memory-to-
```


## PDF page 698

```text
      Table 17.3 IBM 3090 Vector Facility: Arithmetic and Logical Instructions

                                                   Data Types

                                     Floating-Point

       Operation                    Long        Short       Binary or Logical                              Operand Locations
       Add                           FL          FS                 BI               V + VSV           V + SSV         Q + VSV      Q + SSV
       Subtract                      FL          FS                 BI               V - VSV           V - SSV         Q - VSV      Q - SSV
       Multiply                      FL          FS                 BI               V * VSV           V * VSV         Q * VSV      Q * SSV
       Divide                        FL          FS                 —                 V兾V S V           V兾S S V         Q兾V S V      Q兾S S V
       Compare                       FL          FS                 BI                V#VSV             V#SSV           Q#VSV        Q#SSV
       Multiply and Add              FL          FS                 —                                 V + V * SSV    V + Q * VSV   V + Q * SSV
       Multiply and Subtract         FL          FS                 —                                 V - V * SSV    V - Q * VSV   V - Q * SSV
       Multiply and Accumulate       FL          FS                 —                P + #VSV          P + #SSV
       Complement                    FL          FS                 BI                 -V S V
       Positive Absolute             FL          FS                 BI                 ƒVƒ S V
       Negative Absolute             FL          FS                 BI                - ƒV ƒ S V
       Maximum                       FL          FS                 —                                                  Q#VSQ
       Maximum Absolute              FL          FS                 —                                                  Q#VSQ
       Minimum                       FL          FS                 —                                                  Q#VSQ
       Shift Left Logical             —          —                  LO                 #VSV
       Shift Right Logical            —          —                  LO                 #VSV
       And                            —          —                  LO               V&VSV             V&SSV           Q&VSV        Q&SSV
       OR                             —          —                  LO                VƒV S V           VƒS S V         QƒV S V      Qƒ S S V
       Exclusive-OR                   —          —                  LO               V{VSV             V{SSV           Q{VSV        Q{SSV

       Explanation:   Data Types                      Operand Locations
                      FL Long floating point          V Vector register
                      FS Short floating point         S Storage
                      BI Binary integer               Q Scalar (general or floating-point register)
                      LO Logical                      P Partial sums in vector register
                                                      # Special operation
675
```


## PDF page 699

```text
       register load and register-to-memory store instructions. Note that many of the in-
       structions use a three-operand format. Also, many instructions have a number of
       variants, depending on the location of the operands. A source operand may be a
       vector register (V), storage (S), or a scalar register (Q). The target is always a vec-
       tor register, except for comparison, the result of which goes into the vector-mask
       register. With all these variants, the total number of opcodes (distinct instructions)
       is 171. This rather large number, however, is not as expensive to implement as
       might be imagined. Once the machine provides the arithmetic units and the data
       paths to feed operands from storage, scalar registers, and vector registers to the
       vector pipelines, the major hardware cost has been incurred. The architecture can,
       with little difference in cost, provide a rich set of variants on the use of those regis-
       ters and pipelines.
              Most of the instructions in Table 17.3 are self-explanatory. The two summa-
       tion instructions warrant further explanation. The accumulate operation adds to-
       gether the elements of a single vector (ACCUMULATE) or the elements of the
       product of two vectors (MULTIPLY-AND-ACCUMULATE). These instructions
       present an interesting design problem. We would like to perform this operation as
       rapidly as possible, taking full advantage of the ALU pipeline. The difficulty is that
       the sum of two numbers put into the pipeline is not available until several cycles
       later. Thus, the third element in the vector cannot be added to the sum of the first
       two elements until those two elements have gone through the entire pipeline. To
       overcome this problem, the elements of the vector are added in such a way as to
       produce four partial sums. In particular, elements 0, 4, 8, 12, . . ., 124 are added in
       that order to produce partial sum 0; elements 1, 5, 9, 13, . . ., 125 to partial sum 1;
       elements 2, 6, 10, 14, . . ., 126 to partial sum 2; and elements 3, 7, 11, 15, . . ., 127 to
       partial sum 4. Each of these partial sums can proceed through the pipeline at top
       speed, because the delay in the pipeline is roughly four cycles. A separate vector
       register is used to hold the partial sums. When all elements of the original vector
       have been processed, the four partial sums are added together to produce the final
       result. The performance of this second phase is not critical, because only four vec-
       tor elements are involved.


 17.8 RECOMMENDED READING AND WEB SITE

       [CATA94] surveys the principles of multiprocessors and examines SPARC-based SMPs in
       detail. SMPs are also covered in some detail in [STON93] and [HWAN93].
              [MILE00] is an overview of cache coherence algorithms and techniques for multi-
       processors, with an emphasis on performance issues. Another survey of the issues relating to
       cache coherence in multiprocessors is [LILJ93]. [TOMA93] contains reprints of many of the
       key papers on the subject.
              [UNGE02] is an excellent survey of the concepts of multithreaded processors and chip
       multiprocessors. [UNGE03] is a lengthy survey of both proposed and current multithreaded
       processors that use explicit multithreading.
              A thorough treatment of clusters can be found in [BUYY99a] and [BUYY99b].
       [WEYG01] is a less technical survey of clusters, with good commentary on various commer-
       cial products. [DESA05] describes IBM’s blade server architecture.
              Good discussions of vector computation can be found in [STON93] and [HWAN93].
```


## PDF page 700

```text
         BUYY99a Buyya, R. High-Performance Cluster Computing: Architectures and Systems.
              Upper Saddle River, NJ: Prentice Hall, 1999.
         BUYY99b Buyya, R. High-Performance Cluster Computing: Programming and Applica-
              tions. Upper Saddle River, NJ: Prentice Hall, 1999.
         CATA94 Catanzaro, B. Multiprocessor System Architectures. Mountain View, CA: Sun-
              soft Press, 1994.
         DESA05 Desai, D., et al. “BladeCenter System Overview.” IBM Journal of Research and
              Development, November 2005.
         HWAN93 Hwang, K. Advanced Computer Architecture. New York: McGraw-Hill, 1993.
         LILJ93 Lilja, D. “Cache Coherence in Large-Scale Shared-Memory Multiprocessors:
              Issues and Comparisons.” ACM Computing Surveys, September 1993.
         MILE00 Milenkovic, A. “Achieving High Performance in Bus-Based Shared-Memory
              Multiprocessors.” IEEE Concurrency, July-September 2000.
         STON93 Stone, H. High-Performance Computer Architecture. Reading, MA: Addison-
              Wesley, 1993.
         TOMA93 Tomasevic, M., and Milutinovic, V. The Cache Coherence Problem in Shared-
              Memory Multiprocessors: Hardware Solutions. Los Alamitos, CA: IEEE Computer
              Society Press, 1993.
         UNGE02 Ungerer, T.; Rubic, B.; and Silc, J. “Multithreaded Processors.” The Computer
              Journal, No. 3, 2002.
         UNGE03 Ungerer, T.; Rubic, B.; and Silc, J. “ A Survey of Processors with Explicit Mul-
              tithreading.” ACM Computing Surveys, March, 2003.
         WEYG01 Weygant, P. Clusters for High Availability. Upper Saddle River, NJ: Prentice
              Hall, 2001.




          Recommended Web site:
           • IEEE Computer Society Task Force on Cluster Computing: An international forum to
             promote cluster computing research and education.



 17.9 KEY TERMS, REVIEW QUESTIONS, AND PROBLEMS

Key Terms

 active standby                  MESI protocol                     symmetric multiprocessor
 cache coherence                 multiprocessor                       (SMP)
 cluster                         nonuniform memory access          uniform memory access
 directory protocol                 (NUMA)                            (UMA)
 failback                        passive standby                   uniprocessor
 failover                        snoopy protocol                   vector facility
```


## PDF page 701

```text
       Review Questions
        17.1   List and briefly define three types of computer system organization.
        17.2   What are the chief characteristics of an SMP?
        17.3   What are some of the potential advantages of an SMP compared with a uniprocessor?
        17.4   What are some of the key OS design issues for an SMP?
        17.5   What is the difference between software and hardware cache coherent schemes?
        17.6   What is the meaning of each of the four states in the MESI protocol?
        17.7   What are some of the key benefits of clustering?
        17.8   What is the difference between failover and failback?
        17.9   What are the differences among UMA, NUMA, and CC-NUMA?


       Problems
        17.1   Let ␣ be the percentage of program code that can be executed simultaneously by
               n processors in a computer system. Assume that the remaining code must be exe-
               cuted sequentially by a single processor. Each processor has an execution rate of
               x MIPS.
               a. Derive an expression for the effective MIPS rate when using the system for exclu-
                   sive execution of this program, in terms of n, ␣, and x.
               b. If n = 16 and x = 4 MIPS, determine the value of ␣ that will yield a system per-
                   formance of 40 MIPS.
        17.2   A multiprocessor with eight processors has 20 attached tape drives. There are a
               large number of jobs submitted to the system that each require a maximum of four
               tape drives to complete execution. Assume that each job starts running with only
               three tape drives for a long period before requiring the fourth tape drive for a
               short period toward the end of its operation. Also assume an endless supply of
               such jobs.
               a. Assume the scheduler in the OS will not start a job unless there are four tape dri-
                   ves available. When a job is started, four drives are assigned immediately and are
                   not released until the job finishes. What is the maximum number of jobs that can
                   be in progress at once? What are the maximum and minimum number of tape dri-
                   ves that may be left idle as a result of this policy?
               b. Suggest an alternative policy to improve tape drive utilization and at the same
                   time avoid system deadlock. What is the maximum number of jobs that can be in
                   progress at once? What are the bounds on the number of idling tape drives?
        17.3   Can you foresee any problem with the write-once cache approach on bus-based mul-
               tiprocessors? If so, suggest a solution.
        17.4   Consider a situation in which two processors in an SMP configuration, over time, re-
               quire access to the same line of data from main memory. Both processors have a cache
               and use the MESI protocol. Initially, both caches have an invalid copy of the line.
               Figure 17.22 depicts the consequence of a read of line x by Processor P1. If this is the
               start of a sequence of accesses, draw the subsequent figures for the following sequence:
               1. P2 reads x.
               2. P1 writes to x (for clarity, label the line in P1’s cache x¿).
               3. P1 writes to x (label the line in P1’s cache x–).
               4. P2 reads x.
        17.5   Figure 17.23 shows the state diagrams of two possible cache coherence protocols.
               Deduce and explain each protocol, and compare each to MESI.
        17.6   Consider an SMP with both L1 and L2 caches using the MESI protocol. As explained
               in Section 17.3, one of four states is associated with each line in the L2 cache. Are all
               four states also needed for each line in the L1 cache? If so, why? If not, explain which
               state or states can be eliminated.
```


## PDF page 702

```text
                                                                                   Main
                                                                                  memory


                                                                              x

                                                            Memory
                                                             access


                                           Cache                                                             Cache
                                                                                                                                           Snoop
                                           x


                                                    Processor                                                      Processor
                                                        1                                                              2



                                                I               E                                                          I


                                     Figure 17.22 MESI Example: Processor 1 Reads Line x


                  17.7    An earlier version of the IBM mainframe, the S/390 G4, used three levels of cache. As
                          with the z990, only the first level was on the processor chip [called the processor unit
                          (PU)]. The L2 cache was also similar to the z990. An L3 cache was on a separate chip
                          that acted as a memory controller, and was interposed between the L2 caches and the
                          memory cards. Table 17.4 shows the performance of a three-level cache arrangement
                          for the IBM S/390. The purpose of this problem is to determine whether the inclusion
                          of the third level of cache seems worthwhile. Determine the access penalty (average
                          number of PU cycles) for a system with only an L1 cache, and normalize that value to
                          1.0. Then determine the normalized access penalty when both an L1 and L2 cache are
                          used, and the access penalty when all three caches are used. Note the amount of
                          improvement in each case and state your opinion on the value of the L3 cache.


        R( j)                                                                          R( j )
                            R(i)           W(i)                     R(i)                                                   R(i)                             R(i)

W( j)           Invalid                                 Valid          W(i)       W( j )        Invalid                                            Shared      Z( j)

    Z( j)                    W( j)       Z(i)                       R( j )            Z( j )                       W( j)                  Z(i)              R( j )




                                                                                                                                        R( j)
            W(i)  Write to line by processor i                                                     W( j)           W(i)
            R(i)  Read line by processor i                                                                                                      W(i)
            Z(i)  Displace line by cache i                                                               Z(i)
            W( j)  Write to line by processor j ( j  i)
            R( j)  Read line by processor j ( j  i)
            Z( j)  Displace line by cache j ( j  i)
                                                                                                                        Exclusive
                     Note: State diagrams are for a
                         given line in cache i                                                              R(i)

                                                                                                                 W(i)          Z( j )

Figure 17.23 Two Cache Coherence Protocols
```


## PDF page 703

```text
        Table 17.4 Typical Cache Hit Rate on S/390 SMP Configuration [MAK97]

                                           Access Penalty
         Memory Subsystem                   (PU cycles)               Cache Size          Hit Rate (%)

            L1 cache                               1                         32 KB              89
            L2 cache                               5                     256 KB                  5
            L3 cache                              14                         2 MB                3
                Memory                            32                         8 GB                3


         17.8     a. Consider a uniprocessor with separate data and instruction caches, with hit ratios of
                      Hd and Hi, respectively. Access time from processor to cache is c clock cycles, and
                      transfer time for a block between memory and cache is b clock cycles. Let fi be the
                      fraction of memory accesses that are for instructions, and fd is the fraction of dirty
                      lines in the data cache among lines replaced. Assume a write-back policy and deter-
                      mine the effective memory access time in terms of the parameters just defined.
                  b. Now assume a bus-based SMP in which each processor has the characteristics of
                      part (a). Every processor must handle cache invalidation in addition to memory
                      reads and writes. This affects effective memory access time. Let finv be the fraction
                      of data references that cause invalidation signals to be sent to other data caches.
                      The processor sending the signal requires t clock cycles to complete the invalida-
                      tion operation. Other processors are not involved in the invalidation operation.
                      Determine the effective memory access time.
         17.9     What organizational alternative is suggested by each of the illustrations in Figure 17.24?
        17.10     In Figure 17.8, some of the diagrams show horizontal rows that are partially filled. In
                  other cases, there are rows that are completely blank. These represent two different
                  types of loss of efficiency. Explain.
        17.11     Consider the pipeline depiction in Figure 12.13b, which is redrawn in Figure 17.25a,
                  with the fetch and decode stages ignored, to represent the execution of thread A. Fig-
                  ure 17.25b illustrates the execution of a separate thread B. In both cases, a simple
                  pipelined processor is used.
                  a. Show an instruction issue diagram, similar to Figure 17.8a, for each of the two threads.
                  b. Assume that the two threads are to be executed in parallel on a chip multiproces-
                      sor, with each of the two processors on the chip using a simple pipeline. Show an




                (a)                         (b)                        (c)                       (d)

      Figure 17.24 Diagram for Problem 18.9
```


## PDF page 704

```text
                             CO FO EI WO                       CO FO EI WO

                        1    A1                            1   B1

                        2    A2 A1                         2   B2 B1

                        3    A3 A2 A1                      3   B3 B2 B1

                        4    A4 A3 A2 A1                   4   B4 B3 B2 B1

                        5    A5 A4 A3 A2                   5              B3 B2

                        6                   A3             6                 B3
               Cycle


                        7                                  7   B5 B4

                        8 A15                              8   B6 B5 B4

                        9 A16 A15                          9   B7 B6 B5 B4

                        10        A16 A15                 10        B7 B6 B5

                        11              A16 A15           11              B7 B6

                        12                  A16           12                 B7

                                  (a)                               (b)

               Figure 17.25 Two Threads of Execution


           instruction issue diagram similar to Figure 17.8k. Also show a pipeline execution
           diagram in the style of Figure 17.25.
        c. Assume a two-issue superscalar architecture. Repeat part (b) for an interleaved
           multithreading superscalar implementation, assuming no data dependencies.
           Note: There is no unique answer; you need to make assumptions about latency
           and priority.
        d. Repeat part c for a blocked multithreading superscalar implementation.
        e. Repeat for a four-issue SMT architecture.
17.12   The following code segment needs to be executed 64 times for the evaluation of the
        vector arithmetic expression: D(I) = A(I) + B(I) * C(I) for 0 … I … 63.
                       Load R1, B(I)         兾R1 ; Memory(␣ + I)兾
                       Load R2, C(I)         兾R2 ; Memory(␤ + I)兾
                       Multiply R1, R2       兾R1 ; (R1) * (R2)兾
                       Load R3, A(I)         兾R3 ; Memory(␥ + I)兾
                       Add R3, R1            兾R3 ; (R3) + (R1)兾
                       Load D1, R3           兾Memory(␪ + I) ; (R3)兾
        where R1, R2, and R3 are processor registers, and ␣, ␤, ␥, ␪ are the starting main
        memory addresses of arrays B(I), C(I), A(I), and D(I), respectively. Assume four
        clock cycles for each Load or Store, two cycles for the Add, and eight cycles for the
        Multiplier on either a uniprocessor or a single processor in an SIMD machine.
        a. Calculate the total number of processor cycles needed to execute this code seg-
            ment repeatedly 64 times on a SISD uniprocessor computer sequentially, ignoring
            all other time delays.
        b. Consider the use of an SIMD computer with 64 processing elements to execute
            the vector operations in six synchronized vector instructions over 64-component
            vector data and both driven by the same-speed clock. Calculate the total execu-
            tion time on the SIMD machine, ignoring instruction broadcast and other delays.
        c. What is the speedup gain of the SIMD computer over the SISD computer?
```


## PDF page 705

```text
       17.13   Produce a vectorized version of the following program:
                             DO 20 I  1, N
                             B(I, 1)  0
                             DO 10 J  1, M
                             A(I)  A(I)  B(I, J)  C(I, J)
                          10 CONTINUE
                             D(I)  E(I)  A(I)
                          20 CONTINUE
       17.14   An application program is executed on a nine-computer cluster. A benchmark pro-
               gram took time T on this cluster. Further, it was found that 25% of T was time in
               which the application was running simultaneously on all nine computers. The remain-
               ing time, the application had to run on a single computer.
               a. Calculate the effective speedup under the aforementioned condition as compared
                   to executing the program on a single computer. Also calculate ␣, the percentage
                   of code that has been parallelized (programmed or compiled so as to use the clus-
                   ter mode) in the preceding program.
               b. Suppose that we are able to effectively use 17 computers rather than 9 comput-
                   ers on the parallelized portion of the code. Calculate the effective speedup that
                   is achieved.
       17.15   The following FORTRAN program is to be executed on a computer, and a parallel
               version is to be executed on a 32-computer cluster.
                          L1:       DO 10 I  1, 1024
                          L2:              SUM(I)  0
                          L3:              DO 20 J  1, I
                          L4: 20                    SUM(I)  SUM(I)  I
                          L5: 10    CONTINUE
               Suppose lines 2 and 4 each take two machine cycle times, including all processor and
               memory-access activities. Ignore the overhead caused by the software loop control
               statements (lines 1, 3, 5) and all other system overhead and resource conflicts.
               a. What is the total execution time (in machine cycle times) of the program on a sin-
                   gle computer?
               b. Divide the I-loop iterations among the 32 computers as follows: Computer 1 exe-
                   cutes the first 32 iterations (I = 1 to 32), processor 2 executes the next 32 itera-
                   tions, and so on. What are the execution time and speedup factor compared with
                   part (a)? (Note that the computational workload, dictated by the J-loop, is unbal-
                   anced among the computers.)
               c. Explain how to modify the parallelizing to facilitate a balanced parallel execution of
                   all the computational workload over 32 computers. By a balanced load is meant an
                   equal number of additions assigned to each computer with respect to both loops.
               d. What is the minimum execution time resulting from the parallel execution on 32
                   computers? What is the resulting speedup over a single computer?
       17.16   Consider the following two versions of a program to add two vectors:


                L1:    DO 10 I  1, N                    DOALL K  1, M
                L2:     A(I)  B(I)  C(I)                DO 10 I  L(K1)  1, KL
                L3: 10 CONTINUE                            A(I)  B(I)  C(I)
                L4:    SUM  0                        10  CONTINUE
                L5:    DO 20 J  1, N                     SUM(K)  0
                L6:     SUM  SUM  A(J)                  DO 20 J  1, L
                L7: 20 CONTINUE                            SUM(K)  SUM(K)  A(L(K–1)  J)
                                                      20  CONTINUE
                                                         ENDALL
```


## PDF page 706

```text
a. The program on the left executes on a uniprocessor. Suppose each line of code L2,
   L4, and L6 takes one processor clock cycle to execute. For simplicity, ignore the
   time required for the other lines of code. Initially all arrays are already loaded in
   main memory and the short program fragment is in the instruction cache. How
   many clock cycles are required to execute this program?
b. The program on the right is written to execute on a multiprocessor with M proces-
   sors. We partition the looping operations into M sections with L = N兾M elements
   per section. DOALL declares that all M sections are executed in parallel. The re-
   sult of this program is to produce M partial sums. Assume that k clock cycles are
   needed for each interprocessor communication operation via the shared memory
   and that therefore the addition of each partial sum requires k cycles. An l-level bi-
   nary adder tree can merge all the partial sums, where l = log2 M. How many cy-
   cles are needed to produce the final sum?
c. Suppose N = 220 elements in the array and M = 256. What is the speedup
   achieved by using the multiprocessor? Assume k = 200. What percentage is this
   of the theoretical speedup of a factor of 256?
```
