# Reader’s Guide

Source: William Stallings, Computer Organization and Architecture, 8th edition (2010).


## PDF page 24

```text
                                       CHAPTER

READER’S GUIDE
  0.1   Outline of the Book
  0.2   A Roadmap for Readers and Instructors
  0.3   Why Study Computer Organization and Architecture?
  0.4   Internet and Web Resources
             Web Sites for This Book
             Other Web Sites
             USENET Newsgroups




                                                            1
```


## PDF page 25

```text
       This book, with its accompanying Web site, covers a lot of material. In this chapter, we
       give the reader an overview.


    0.1 OUTLINE OF THE BOOK

       The book is organized into five parts:
            Part One: Provides an overview of computer organization and architecture
            and looks at how computer design has evolved.
            Part Two: Examines the major components of a computer and their intercon-
            nections, both with each other and the outside world. This part also includes a
            detailed discussion of internal and external memory and of input–output
            (I/O). Finally, the relationship between a computer’s architecture and the op-
            erating system running on that architecture is examined.
            Part Three: Examines the internal architecture and organization of the proces-
            sor. This part begins with an extended discussion of computer arithmetic. Then
            it looks at the instruction set architecture. The remainder of the part deals with
            the structure and function of the processor, including a discussion of reduced
            instruction set computer (RISC) and superscalar approaches.
            Part Four: Discusses the internal structure of the processor’s control unit and
            the use of microprogramming.
            Part Five: Deals with parallel organization, including symmetric multiprocess-
            ing, clusters, and multicore architecture.
             A number of online chapters and appendices at this book’s Web site cover
       additional topics relevant to the book.
             A more detailed, chapter-by-chapter summary of each part appears at the
       beginning of that part.
             This text is intended to acquaint you with the design principles and implemen-
       tation issues of contemporary computer organization and architecture. Accordingly,
       a purely conceptual or theoretical treatment would be inadequate. This book uses
       examples from a number of different machines to clarify and reinforce the concepts
       being presented. Many, but by no means all, of the examples are drawn from two
       computer families: the Intel x86 family and the ARM (Advanced RISC Machine)
       family. These two systems together encompass most of the current computer design
       trends. The Intel x86 architecture is essentially a complex instruction set computer
       (CISC) with some RISC features, while the ARM is essentially a RISC. Both sys-
       tems make use of superscalar design principles and both support multiple processor
       and multicore configurations.


    0.2 A ROADMAP FOR READERS AND INSTRUCTORS

       This book follows a top-down approach to the presentation of the material. As we
       discuss in more detail in Section 1.2, a computer system can be viewed as a hierar-
       chical structure. At a top level, we are concerned with the major components of
```


## PDF page 26

```text
   the computers: processor, I/O, memory, peripheral devices. Part Two examines
   these components and looks in some detail at each component except the proces-
   sor. This approach allows us to see the external functional requirements that drive
   the processor design, setting the stage for Part Three. In Part Three, we examine
   the processor in great detail. Because we have the context provided by Part Two,
   we are able, in Part Three, to see the design decisions that must be made so that
   the processor supports the overall function of the computer system. Next, in Part
   Four, we look at the control unit, which is at the heart of the processor. Again, the
   design of the control unit can best be explained in the context of the function it
   performs within the context of the processor. Finally, Part Five examines systems
   with multiple processors, including clusters, multiprocessor computers, and multi-
   core computers.


0.3 WHY STUDY COMPUTER ORGANIZATION
    AND ARCHITECTURE?

   The IEEE/ACM Computer Curricula 2001, prepared by the Joint Task Force on
   Computing Curricula of the IEEE (Institute of Electrical and Electronics Engineers)
   Computer Society and ACM (Association for Computing Machinery), lists computer
   architecture as one of the core subjects that should be in the curriculum of all stu-
   dents in computer science and computer engineering. The report says the following:

           The computer lies at the heart of computing. Without it most of
           the computing disciplines today would be a branch of theoretical
           mathematics. To be a professional in any field of computing today,
           one should not regard the computer as just a black box that exe-
           cutes programs by magic. All students of computing should acquire
           some understanding and appreciation of a computer system’s func-
           tional components, their characteristics, their performance, and
           their interactions. There are practical implications as well. Students
           need to understand computer architecture in order to structure a
           program so that it runs more efficiently on a real machine. In se-
           lecting a system to use, they should be able to understand the
           tradeoff among various components, such as CPU clock speed vs.
           memory size.

        A more recent publication of the task force, Computer Engineering 2004
   Curriculum Guidelines, emphasized the importance of Computer Architecture and
   Organization as follows:

           Computer architecture is a key component of computer engineer-
           ing and the practicing computer engineer should have a practical
           understanding of this topic. It is concerned with all aspects of the
           design and organization of the central processing unit and the inte-
           gration of the CPU into the computer system itself. Architecture
           extends upward into computer software because a processor’s
```


## PDF page 27

```text
                architecture must cooperate with the operating system and system
                software. It is difficult to design an operating system well without
                knowledge of the underlying architecture. Moreover, the computer
                designer must have an understanding of software in order to imple-
                ment the optimum architecture.
                      The computer architecture curriculum has to achieve multi-
                ple objectives. It must provide an overview of computer architec-
                ture and teach students the operation of a typical computing
                machine. It must cover basic principles, while acknowledging the
                complexity of existing commercial systems. Ideally, it should rein-
                force topics that are common to other areas of computer engineer-
                ing; for example, teaching register indirect addressing reinforces
                the concept of pointers in C. Finally, students must understand how
                various peripheral devices interact with, and how they are inter-
                faced to a CPU.

             [CLEM00] gives the following examples as reasons for studying computer
       architecture:
          1. Suppose a graduate enters the industry and is asked to select the most cost-
             effective computer for use throughout a large organization. An understanding
             of the implications of spending more for various alternatives, such as a larger
             cache or a higher processor clock rate, is essential to making the decision.
          2. Many processors are not used in PCs or servers but in embedded systems. A de-
             signer may program a processor in C that is embedded in some real-time or
             larger system, such as an intelligent automobile electronics controller. Debugging
             the system may require the use of a logic analyzer that displays the relationship
             between interrupt requests from engine sensors and machine-level code.
          3. Concepts used in computer architecture find application in other courses. In
             particular, the way in which the computer provides architectural support for
             programming languages and operating system facilities reinforces concepts
             from those areas.
             As can be seen by perusing the table of contents of this book, computer orga-
       nization and architecture encompasses a broad range of design issues and concepts.
       A good overall understanding of these concepts will be useful both in other areas of
       study and in future work after graduation.


    0.4 INTERNET AND WEB RESOURCES

       There are a number of resources available on the Internet and the Web that support
       this book and help readers keep up with developments in this field.

       Web Sites for This Book
       There is a Web page for this book at WilliamStallings.com/COA/COA8e.html. See the
       layout at the beginning of this book for a detailed description of that site.
```


## PDF page 28

```text
      An errata list for this book will be maintained at the Web site and updated as
needed. Please e-mail any errors that you spot to me. Errata sheets for my other
books are at WilliamStallings.com.
      I also maintain the Computer Science Student Resource Site, at WilliamStallings
.com/StudentSupport.html. The purpose of this site is to provide documents, informa-
tion, and links for computer science students and professionals. Links and docu-
ments are organized into six categories:
   • Math: Includes a basic math refresher, a queuing analysis primer, a number
     system primer, and links to numerous math sites.
   • How-to: Advice and guidance for solving homework problems, writing techni-
     cal reports, and preparing technical presentations.
   • Research resources: Links to important collections of papers, technical re-
     ports, and bibliographies.
   • Miscellaneous: A variety of other useful documents and links.
   • Computer science careers: Useful links and documents for those considering a
     career in computer science.
   • Humor and other diversions: You have to take your mind off your work once
     in a while.

Other Web Sites
There are numerous Web sites that provide information related to the topics of this
book. In subsequent chapters, lists of specific Web sites can be found in the
Recommended Reading and Web Sites section. Because the addresses for Web sites
tend to change frequently, the book does not provide URLs. For all of the Web sites
listed in the book, the appropriate link can be found at this book’s Web site. Other
links not mentioned in this book will be added to the Web site over time.
      The following are Web sites of general interest related to computer organiza-
tion and architecture:
   • WWW Computer Architecture Home Page: A comprehensive index to infor-
     mation relevant to computer architecture researchers, including architecture
     groups and projects, technical organizations, literature, employment, and com-
     mercial information
   • CPU Info Center: Information on specific processors, including technical pa-
     pers, product information, and latest announcements
   • Processor Emporium: Interesting and useful collection of information
   • ACM Special Interest Group on Computer Architecture: Information on
     SIGARCH activities and publications
   • IEEE Technical Committee on Computer Architecture: Copies of TCAA
     newsletter

USENET Newsgroups
A number of USENET newsgroups are devoted to some aspect of computer orga-
nization and architecture. As with virtually all USENET groups, there is a high
```


## PDF page 29

```text
       noise-to-signal ratio, but it is worth experimenting to see if any meet your needs. The
       most relevant are as follows:
          • comp.arch: A general newsgroup for discussion of computer architecture.
            Often quite good.
          • comp.arch.arithmetic: Discusses computer arithmetic algorithms and standards.
          • comp.arch.storage: Discussion ranges from products to technology to practical
            usage issues.
          • comp.parallel: Discusses parallel computers and applications.
```
