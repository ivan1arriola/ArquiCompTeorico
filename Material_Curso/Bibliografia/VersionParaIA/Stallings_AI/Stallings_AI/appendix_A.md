# Projects for Teaching Computer Organization and Architecture

Source: William Stallings, Computer Organization and Architecture, 8th edition (2010).


## PDF page 730

```text
APPENDIX A
        PROJECTS FOR TEACHING COMPUTER
        ORGANIZATION AND ARCHITECTURE
   A.1 Interactive Simulations
   A.2 Research Projects
   A.3 Simulation Projects
             SimpleScalar
             SMPCache
   A.4 Assembly Language Projects
   A.5 Reading/Report Assignments
   A.6 Writing Assignments
   A.7 Test Bank




                                         707
```


## PDF page 731

```text
708   APPENDIX A / PROJECTS FOR TEACHING COMPUTER ORGANIZATION

       Many instructors believe that research or implementation projects are crucial to the clear
       understanding of the concepts of computer organization and architecture.Without pro-
       jects, it may be difficult for students to grasp some of the basic concepts and interactions
       among components.Projects reinforce the concepts introduced in the book,give students
       a greater appreciation of the inner workings of processors and computer systems,and can
       motivate students and give them confidence that they have mastered the material.
               In this text, I have tried to present the concepts of computer organization and
       architecture as clearly as possible and have provided numerous homework prob-
       lems to reinforce those concepts. Many instructors will wish to supplement this ma-
       terial with projects. This appendix provides some guidance in that regard and
       describes support material available in the instructor’s manual. The support mater-
       ial covers six types of projects and other student exercises:
          • Interactive simulations
          • Research projects
          • Simulation projects
          • Assembly language projects
          • Reading/report assignments
          • Writing assignments
          • Test bank


 A.1 INTERACTIVE SIMULATIONS

       New to this edition is the incorporation of interactive simulations. These simulations
       provide a powerful tool for understanding the complex design features of a modern
       computer system.Today’s students want to be able to visualize the various complex com-
       puter systems mechanisms on their own computer screen. A total of 20 simulations are
       used to illustrate key functions and algorithms in computer organization and architec-
       ture design. Table A.1 lists the simulations by chapter.At the relevant point in the book,
       an icon indicates that a relevant interactive simulation is available online for student use.
             Because the simulations enable the user to set initial conditions, they can serve
       as the basis for student assignments. The Instructor’s Resource Center (IRC) for this
       book includes a set of assignments, one set for each of the interactive simulations.
       Each assignment includes a several specific problems that can be assigned to students.
             The interactive simulations were developed under the direction of Professor
       Israel Koren, at the University of Massachusetts Department of Electrical and
       Computer Engineering. Aswin Sreedhar of the University of Massachusetts devel-
       oped the interactive simulation assignments.


 A.2 RESEARCH PROJECTS

       An effective way of reinforcing basic concepts from the course and for teaching stu-
       dents research skills is to assign a research project. Such a project could involve a lit-
       erature search as well as a Web search of vendor products, research lab activities, and
       standardization efforts. Projects could be assigned to teams or, for smaller projects, to
```


## PDF page 732

```text
                                                                      A.2 / RESEARCH PROJECTS               709
Table A.1 Computer Organization and Architecture—Interactive Simulations by Chapter

                                          Chapter 4—Cache Memory
 Cache Simulator                           Emulates small sized caches based on a user-input cache model and
                                           displays the cache contents at the end of the simulation cycle based
                                           on an input sequence which is entered by the user, or randomly
                                           generated if so selected.
 Cache Time Analysis                       Demonstrates Average Memory Access Time analysis for the cache
                                           parameters you specify.
 Multitask Cache Demonstrator              Models cache on a system that supports multitasking.
 Selective Victim Cache Simulator          Compares three different cache policies.
                                         Chapter 5—Internal Memory
 Interleaved Memory Simulator              Demonstrates the effect of interleaving memory.
                                         Chapter 6—External Memory
 RAID                                      Determine storage efficiency and reliability.
                                           Chapter 7—Input/Output
 I/O System Design Tool                    Evaluates comparative cost and performance of different I/O
                                           systems.
                                           Chapter 8—OS Support
 Page Replacement Algorithms               Compares LRU, FIFO, and Optimal.
 More Page Replacement Algorithms          Compares a number of policies.
                                    Chapter 12—CPU Structure and Function
 Reservation Table Analyzer                Evaluates reservation tables. which are a way of representing the
                                           task flow pattern of a pipelined system.
 Branch Prediction                         Demonstrates three different branch prediction schemes.
 Branch Target Buffer                      Combined branch predictor/branch target buffer simulator.
                               Chapter 13—Reduced Instruction Set Computers
 MIPS 5-Stage Pipeline                     Simulates the pipeline.
 Loop Unrolling                            Simulates the loop unrolling software technique for exploiting
                                           instruction-level parallelism.
                     Chapter 14—Instruction-Level Parallelism and Superscalar Processors
 Pipeline with Static vs. Dynamic          A more complex simulation of the MIPS pipeline.
 Scheduling
 Reorder Buffer Simulator                  Simulates instruction reordering in a RISC pipeline.
 Scoreboarding Technique for Dynamic       Simulation of an instruction scheduling technique used in a number
 Scheduling                                of processors.
 Tomasulo’s Algorithm                      Simulation of another instruction scheduling technique.
 Alternative Simulation of Tomasulo’s      Another simulation of Tomasulo’s algorithm.
 Algorithm
                                        Chapter 17—Parallel Processing
 Vector Processor Simulation               Demonstrates execution of vector processing instructions.

         individuals. In any case, it is best to require some sort of project proposal early in the
         term, giving the instructor time to evaluate the proposal for appropriate topic and
         appropriate level of effort. Student handouts for research projects should include
             • A format for the proposal
             • A format for the final report
```


## PDF page 733

```text
710   APPENDIX A / PROJECTS FOR TEACHING COMPUTER ORGANIZATION

          • A schedule with intermediate and final deadlines
          • A list of possible project topics
             The students can select one of the listed topics or devise their own comparable
       project. The IRC includes a suggested format for the proposal and final report as
       well as a list of possible research topics.

 A.3 SIMULATION PROJECTS

       An excellent way to obtain a grasp of the internal operation of a processor and to
       study and appreciate some of the design trade-offs and performance implications is
       by simulating key elements of the processor. Two useful tools that are useful for this
       purpose are SimpleScalar and SMPCache.
             Compared with actual hardware implementation, simulation provides two ad-
       vantages for both research and educational use:
          • With simulation, it is easy to modify various elements of an organization, to
            vary the performance characteristics of various components, and then to ana-
            lyze the effects of such modifications.
          • Simulation provides for detailed performance statistics collection, which can
            be used to understand performance trade-offs.

       SimpleScalar
       SimpleScalar [BURG97, MANJ01a, MANJ01b] is a set of tools that can be used
       to simulate real programs on a range of modern processors and systems. The tool
       set includes compiler, assembler, linker, and simulation and visualization tools.
       SimpleScalar provides processor simulators that range from an extremely fast
       functional simulator to a detailed out-of-order issue, superscalar processor simu-
       lator that supports nonblocking caches and speculative execution. The instruction
       set architecture and organizational parameters may be modified to create a vari-
       ety of experiments.
              The IRC for this book includes a concise introduction to SimpleScalar for
       students, with instructions on how to load and get started with SimpleScalar. The
       manual also includes some suggested project assignments.
              SimpleScalar is a portable software package the runs on most UNIX plat-
       forms. The SimpleScalar software can be downloaded from the SimpleScalar Web
       site. It is available at no cost for noncommercial use.

       SMPCache
       SMPCache is a trace-driven simulator for the analysis and teaching of cache memory
       systems on symmetric multiprocessors [RODR01]. The simulation is based on a model
       built according to the architectural basic principles of these systems. The simulator has
       a full graphic and friendly interface. Some of the parameters that they can be studied
       with the simulator are: program locality; influence of the number of processors, cache
       coherence protocols, schemes for bus arbitration, mapping, replacement policies, cache
       size (blocks in cache), number of cache sets (for set associative caches), number of
       words by block (memory block size).
```


## PDF page 734

```text
                                         A.5 / READING/REPORT ASSIGNMENTS              711
         The IRC for this book includes a concise introduction to SMPCache for stu-
   dents, with instructions on how to load and get started with SMPCache. The manual
   also includes some suggested project assignments.
         SMPCache is a portable software package the runs on PC systems with Win-
   dows. The SMPCache software can be downloaded from the SMPCache Web site. It
   is available at no cost for noncommercial use.


A.4 ASSEMBLY LANGUAGE PROJECTS

   Assembly language programming is often used to teach students low-level hardware
   components and computer architecture basics. CodeBlue is a simplified assembly lan-
   guage program developed at the U. S. Air Force Academy. The goal of the work was to
   develop and teach assembly language concepts using a visual simulator that students
   can learn in a single class. The developers also wanted students to find the language
   motivational and fun to use.The CodeBlue language is much simpler than most simpli-
   fied architecture instruction sets such as the SC123. Still it allows students to develop
   interesting assembly level programs that compete in tournaments, similar to the far
   more complex SPIMbot simulator. Most important, through CodeBlue programming,
   students learn fundamental computer architecture concepts such as instructions and
   data co-residence in memory, control structure implementation, and addressing modes.
          To provide a basis for projects, the developers have built a visual development
   environment that allows students to create a program, see its representation in
   memory, step through the program’s execution, and simulate a battle of competing
   programs in a visual memory environment.
          Projects can be built around the concept of a Core War tournament. Core War
   is a programming game introduced to the public in the early 1980s, which was popu-
   lar for a period of 15 years or so. Core War has four main components: a memory
   array of 8000 addresses, a simplified assembly language Redcode, an executive pro-
   gram called MARS (an acronym for Memory Array Redcode Simulator) and the
   set of contending battle programs. Two battle programs are entered into the mem-
   ory array at randomly chosen positions; neither program knows where the other one
   is. MARS executes the programs in a simple version of time-sharing. The two pro-
   grams take turns: a single instruction of the first program is executed, then a single
   instruction of the second, and so on. What a battle program does during the execu-
   tion cycles allotted to it is entirely up to the programmer. The aim is to destroy the
   other program by ruining its instructions. The CodeBlue environment substitutes
   CodeBlue for Redcode and provides its own interactive execution interface.
          The IRC includes the CodeBlue environment, a user’s manual for students,
   other supporting material, and suggested assignments.


A.5 READING/REPORT ASSIGNMENTS

   Another excellent way to reinforce concepts from the course and to give students
   research experience is to assign papers from the literature to be read and analyzed.
   The IRC site includes a suggested list of papers to be assigned, organized by chapter.
```


## PDF page 735

```text
712   APPENDIX A / PROJECTS FOR TEACHING COMPUTER ORGANIZATION

       The IRC provides a copy of each of the papers. The IRC also includes a suggested
       assignment wording.


 A.6 WRITING ASSIGNMENTS

       Writing assignments can have a powerful multiplier effect in the learning process in
       a technical discipline such as data communications and networking. Adherents of
       the Writing Across the Curriculum (WAC) movement (http://wac.colostate.edu/) re-
       port substantial benefits of writing assignments in facilitating learning. Writing as-
       signments lead to more detailed and complete thinking about a particular topic. In
       addition, writing assignments help to overcome the tendency of students to pursue a
       subject with a minimum of personal engagement, just learning facts and problem-
       solving techniques without obtaining a deep understanding of the subject matter.
             The IRC contains a number of suggested writing assignments, organized by
       chapter. Instructors may ultimately find that this is the most important part of their
       approach to teaching the material. I would greatly appreciate any feedback on this
       area and any suggestions for additional writing assignments.


 A.7 TEST BANK

       A test bank for the book is available at the IRC site for this book. For each chapter,
       the test bank includes true/false, multiple choice, and fill-in-the-blank questions. The
       test bank is an effective way to assess student comprehension of the material.
```
