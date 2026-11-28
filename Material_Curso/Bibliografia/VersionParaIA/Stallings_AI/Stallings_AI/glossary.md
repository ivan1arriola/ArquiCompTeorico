# Glossary

Source: William Stallings, Computer Organization and Architecture, 8th edition (2010).


## PDF page 847

```text
GLOSSARY
absolute address An address in a computer language that identifies a storage location or a device
without the use of any intermediate reference.

accumulator The name of the CPU register in a single-address instruction format. The accumulator,
or AC, is implicitly one of the two operands for the instruction.

address bus That portion of a system bus used for the transfer of an address. Typically, the address
identifies a main memory location or an I/O device.

address space     The range of addresses (memory, I/O) that can be referenced.

arithmetic and logic unit (ALU) A part of a computer that performs arithmetic operations, logic
operations, and related operations.

ASCII American Standard Code for Information Interchange. ASCII is a 7-bit code used to repre-
sent numeric, alphabetic, and special printable characters. It also includes codes for control characters,
which are not printed or displayed but specify some control function.

assembly language A computer-oriented language whose instructions are usually in one-to-one cor-
respondence with computer instructions and that may provide facilities such as the use of macroin-
structions. Synonymous with computer-dependent language.

associative memory A memory whose storage locations are identified by their contents, or by a part
of their contents, rather than by their names or positions.

asynchronous timing A technique in which the occurrence of one event on a bus follows and depends
on the occurrence of a previous event.

autoindexing A form of indexed addressing in which the index register is automatically incremented
or decremented with each memory reference.

base In the numeration system commonly used in scientific papers, the number that is raised to the
power denoted by the exponent and then multiplied by the mantissa to determine the real number rep-
resented (e.g., the number 10 in the expression 2.7 102 = 270).

base address A numeric value that is used as a reference in the calculation of addresses in the execu-
tion of a computer program.

binary operator     An operator that represents an operation on two and only two operands.

bit   In the pure binary numeration system, either of the digits 0 and 1.
block multiplexor channel A multiplexer channel that interleaves blocks of data. See also byte multi-
plexor channel. Contrast with selector channel.

branch prediction A mechanism used by the processor to predict the outcome of a program branch
prior to its execution.

buffer Storage used to compensate for a difference in rate of flow of data, or time of occurrence of
events, when transferring data from one device to another.

740
```


## PDF page 848

```text
                                                                                     GLOSSARY        741
bus A shared communications path consisting of one or a collection of lines. In some computer sys-
tems, CPU, memory, and I/O components are connected by a common bus. Since the lines are shared
by all components, only one component at a time can successfully transmit.

bus arbitration The process of determining which competing bus master will be permitted access to
the bus.

bus master A device attached to a bus that is capable of initiating and controlling communication on
the bus.

byte   A sequence of eight bits. Also referred to as an octet.

byte multiplexor channel A multiplexer channel that interleaves bytes of data. See also block multi-
plexor channel. Contrast with selector channel.

cache A relatively small fast memory interposed between a larger, slower memory and the logic that
accesses the larger memory. The cache holds recently accessed data, and is designed to speed up subse-
quent access to the same data.

cache coherence protocol A mechanism to maintain data validity among multiple caches so
that every data access will always acquire the most recent version of the contents of a main
memory word.

cache line A block of data associated with a cache tag and the unit of transfer between cache and
memory.

cache memory A special buffer storage, smaller and faster than main storage, that is used to hold a
copy of instructions and data in main storage that are likely to be needed next by the processor and
that have been obtained automatically from main storage.

CD-ROM Compact Disk Read-Only Memory. A nonerasable disk used for storing computer data.
The standard system uses 12-cm disks and can hold more than 550 Mbytes.

central processing unit (CPU) That portion of a computer that fetches and executes instructions. It
consists of an Arithmetic and Logic Unit (ALU), a control unit, and registers. Often simply referred to
as a processor.

cluster A group of interconnected, whole computers working together as a unified computing
resource that can create the illusion of being one machine. The term whole computer means a system
that can run on its own, apart from the cluster.

combinational circuit A logic device whose output values, at any given instant, depend only upon the
input values at that time. A combinational circuit is a special case of a sequential circuit that does not
have a storage capability. Synonymous with combinatorial circuit.

compact disk (CD) A nonerasable disk that stores digitized audio information.

computer architecture Those attributes of a system visible to a programmer or, put another way,
those attributes that have a direct impact on the logical execution of a program. Examples of architec-
tural attributes include the instruction set, the number of bits used to represent various data types
(e.g., numbers, characters), I/O mechanisms, and techniques for addressing memory.

computer instruction An instruction that can be recognized by the processing unit of the computer
for which it is designed. Synonymous with machine instruction.
```


## PDF page 849

```text
742    GLOSSARY

computer instruction set A complete set of the operators of the instructions of a computer together
with a description of the types of meanings that can be attributed to their operands. Synonymous with
machine instruction set.

computer organization Refers to the operational units and their interconnections that realize the
architectural specifications. Organizational attributes include those hardware details transparent to the
programmer, such as control signals; interfaces between the computer and peripherals; and the mem-
ory technology used.

conditional jump A jump that takes place only when the instruction that specifies it is executed and
specified conditions are satisfied. Contrast with unconditional jump.

condition code A code that reflects the result of a previous operation (e.g., arithmetic). A CPU may
include one or more condition codes, which may be stored separately within the CPU or as part of a
larger control register. Also known as a flag.

control bus That portion of a system bus used for the transfer of control signals.

control registers CPU registers employed to control CPU operation. Most of these registers are not
user visible.

control storage   A portion of storage that contains microcode.

control unit That part of the CPU that controls CPU operations, including ALU operations, the
movement of data within the CPU, and the exchange of data and control signals across external inter-
faces (e.g., the system bus).

daisy chain A method of device interconnection for determining interrupt priority by connecting the
interrupt sources serially.

data bus That portion of a system bus used for the transfer of data.

data communication Data transfer between devices. The term generally excludes I/O.

decoder A device that has a number of input lines of which any number may carry signals and a num-
ber of output lines of which not more than one may carry a signal, there being a one-to-one correspon-
dence between the outputs and the combinations of input signals.

demand paging     The transfer of a page from auxiliary storage to real storage at the moment of need.

direct access The capability to obtain data from a storage device or to enter data into a storage device
in a sequence independent of their relative position, by means of addresses that indicate the physical
location of the data.

direct address An address that designates the storage location of an item of data to be treated as
operand. Synonymous with one-level address.

direct memory access (DMA) A form of I/O in which a special module, called a DMA module, con-
trols the exchange of data between main memory and an I/O module. The CPU sends a request for the
transfer of a block of data to the DMA module and is interrupted only after the entire block has been
transferred.

disabled interrupt A condition, usually created by the CPU, during which the CPU will ignore inter-
rupt request signals of a specified class.
```


## PDF page 850

```text
                                                                                     GLOSSARY        743
diskette A flexible magnetic disk enclosed in a protective container. Synonymous with flexible disk.
disk pack An assembly of magnetic disks that can be removed as a whole from a disk drive, together
with a container from which the assembly must be separated when operating.
disk stripping A type of disk array mapping in which logically contiguous blocks of data, or strips, are
mapped round-robin to consecutive array members. A set of logically consecutive strips that maps ex-
actly one strip to each array member is referred to as a stripe.
dynamic RAM A RAM whose cells are implemented using capacitors. A dynamic RAM will gradu-
ally lose its data unless it is periodically refreshed.
emulation The imitation of all or part of one system by another, primarily by hardware, so that the
imitating system accepts the same data, executes the same programs, and achieves the same results as
the imitated system.
enabled interrupt A condition, usually created by the CPU, during which the CPU will respond to in-
terrupt request signals of a specified class.
erasable optical disk A disk that uses optical technology but that can be easily erased and rewritten.
Both 3.25-inch and 5.25-inch disks are in use. A typical capacity is 650 Mbytes.
error-correcting code A code in which each character or signal conforms to specific rules of con-
struction so that deviations from these rules indicate the presence of an error and in which some or all
of the detected errors can be corrected automatically.
error-detecting code A code in which each character or signal conforms to specific rules of construc-
tion so that deviations from these rules indicate the presence of an error.
execute cycle That portion of the instruction cycle during which the CPU performs the operation
specified by the instruction opcode.
fetch cycle That portion of the instruction cycle during which the CPU fetches from memory the in-
struction to be executed.
firmware Microcode stored in read-only memory.
fixed-point representation system A radix numeration system in which the radix point is implicitly
fixed in the series of digit places by some convention upon which agreement has been reached.
flip-flop A circuit or device containing active elements, capable of assuming either one of two stable
states at a given time. Synonymous with bistable circuit, toggle.
floating-point representation system A numeration system in which a real number is represented by
a pair of distinct numerals, the real number being the product of the fixed-point part, one of the nu-
merals, and a value obtained by raising the implicit floating-point base to a power denoted by the ex-
ponent in the floating-point representation, indicated by the second numeral.
G   Prefix meaning 230.
gate An electronic circuit that produces an output signal that is a simple Boolean operation on its
input signals.
general-purpose register A register, usually explicitly addressable, within a set of registers, that can
be used for different purposes, for example, as an accumulator, as an index register, or as a special han-
dler of data.
```


## PDF page 851

```text
744    GLOSSARY

global variable A variable defined in one portion of a computer program and used in at least one
other portion of that computer program.

high-performance computing (HPC) A research area dealing with supercomputers and the software
that runs on supercomputers. The emphasis is on scientific applications, which may involve heavy use
of vector and matrix computation, and parallel algorithms.

immediate address The contents of an address part that contains the value of an operand rather than
an address. Synonymous with zero-level address.

indexed address An address that is modified by the content of an index register prior to or during the
execution of a computer instruction.

indexing A technique of address modification by means of index registers.

index register A register whose contents can be used to modify an operand address during the exe-
cution of computer instructions; it can also be used as a counter. An index register may be used to con-
trol the execution of a loop, to control the use of an array, as a switch, for table lookup, or as a pointer.

indirect address   An address of a storage location that contains an address.

indirect cycle That portion of the instruction cycle during which the CPU performs a memory access
to convert an indirect address into a direct address.

input-output (I/O) Pertaining to either input or output, or both. Refers to the movement of data be-
tween a computer and a directly attached peripheral.

instruction address register A special-purpose register used to hold the address of the next instruc-
tion to be executed.

instruction cycle The processing performed by a CPU to execute a single instruction.

instruction format The layout of a computer instruction as a sequence of bits. The format divides the
instruction into fields, corresponding to the constituent elements of the instruction (e.g., opcode,
operands).

instruction issue The process of initiating instruction execution in the processor’s functional units.
This occurs when an instruction moves from the decode stage of the pipeline to the first execute stage
of the pipeline

instruction register A register that is used to hold an instruction for interpretation.

integrated circuit (IC) A tiny piece of solid material, such as silicon, upon which is etched or im-
printed a collection of electronic components and their interconnections.

interrupt A suspension of a process, such as the execution of a computer program, caused by an event
external to that process, and performed in such a way that the process can be resumed. Synonymous
with interruption.

interrupt cycle That portion of the instruction cycle during which the CPU checks for interrupts. If an
enabled interrupt is pending, the CPU saves the current program state and resumes processing at an
interrupt-handler routine.

interrupt-driven I/O A form of I/O. The CPU issues an I/O command, continues to execute subse-
quent instructions, and is interrupted by the I/O module when the latter has completed its work.
```


## PDF page 852

```text
                                                                                    GLOSSARY       745
I/O channel A relatively complex I/O module that relieves the CPU of the details of I/O operations.
An I/O channel will execute a sequence of I/O commands from main memory without the need for
CPU involvement.

I/O controller A relatively simple I/O module that requires detailed control from the CPU or an I/O
channel. Synonymous with device controller.

I/O module One of the major component types of a computer. It is responsible for the control of one
or more external devices (peripherals) and for the exchange of data between those devices and main
memory and/or CPU registers.

I/O processor An I/O module with its own processor, capable of executing its own specialized I/O in-
structions or, in some cases, general-purpose machine instructions.
isolated I/O A method of addressing I/O modules and external devices. The I/O address space is
treated separately from main memory address space. Specific I/O machine instructions must be used.
Compare memory-mapped I/O.

k   Prefix meaning 210 = 1024. Thus, 2 kb = 2048 bits.

local variable   A variable that is defined and used only in one specified portion of a computer
program.

locality of reference The tendency of a processor to access the same set of memory locations repeti-
tively over a short period of time.

M Prefix meaning 220 = 1,048,576. Thus, 2 Mb = 2,097,152 bits.

magnetic disk A flat circular plate with a magnetizable surface layer, on one or both sides of which
data can be stored.

magnetic tape A tape with a magnetizable surface layer on which data can be stored by magnetic
recording.

mainframe A term originally referring to the cabinet containing the central processor unit or “main
frame” of a large batch machine. After the emergence of smaller minicomputer designs in the early
1970s, the traditional larger machines were described as mainframe computers, mainframes. Typical
characteristics of a mainframe are that it supports a large database, has elaborate I/O hardware, and is
used in a central data processing facility.

main memory Program-addressable storage from which instructions and other data can be loaded
directly into registers for subsequent execution or processing.

memory address register (MAR)       A register, in a processing unit, that contains the address of the
storage location being accessed.

memory buffer register (MBR) A register that contains data read from memory or data to be written
to memory.

memory cycle time The inverse of the rate at which memory can be accessed. It is the minimum time
between the response to one access request (read or write) and the response to the next access request.

memory-mapped I/O A method of addressing I/O modules and external devices. A single address
space is used for both main memory and I/O addresses, and the same machine instructions are used
both for memory read/write and for I/O.
```


## PDF page 853

```text
746    GLOSSARY

microcomputer A computer system whose processing unit is a microprocessor. A basic microcomputer
includes a microprocessor, storage, and an input/output facility, which may or may not be on one chip.

microinstruction An instruction that controls data flow and sequencing in a processor at a more fun-
damental level than machine instructions. Individual machine instructions and perhaps other functions
may be implemented by microprograms.

micro-operation An elementary CPU operation, performed during one clock pulse.

microprocessor A processor whose elements have been miniaturized into one or a few integrated
circuits.

microprogram A sequence of microinstructions that are in special storage where they can be dynam-
ically accessed to perform various functions.

microprogrammed CPU A CPU whose control unit is implemented using microprogramming.

microprogramming language      An instruction set used to specify microprograms.

multiplexer A combinational circuit that connects multiple inputs to a single output. At any time,
only one of the inputs is selected to be passed to the output.

multiplexor channel A channel designed to operate with a number of I/O devices simultaneously.
Several I/O devices can transfer records at the same time by interleaving items of data. See also byte
multiplexor channel, block multiplexor channel.

multiprocessor A computer that has two or more processors that have common access to a main
storage.

multiprogramming A mode of operation that provides for the interleaved execution of two or more
computer programs by a single processor.

multitasking A mode of operation that provides for the concurrent performance or interleaved exe-
cution of two or more computer tasks. The same as multiprogramming, using different terminology.

nonuniform memory access (NUMA) multiprocessor A shared-memory multiprocessor in which the
access time from a given processor to a word in memory varies with the location of the memory word.

nonvolatile memory Memory whose contents are stable and do not require a constant power source.

nucleus That portion of an operating system that contains its basic and most frequently used func-
tions. Often, the nucleus remains resident in main memory.

ones complement representation Used to represent binary integers. A positive integer is represented
as in sign magnitude. A negative integer is represented by reversing each bit in the representation of a
positive integer of the same magnitude.

opcode Abbreviated form for operation code.

operand An entity on which an operation is performed.

operating system Software that controls the execution of programs and that provides services such as
resource allocation, scheduling, input/output control, and data management.

operation code A code used to represent the operations of a computer. Usually abbreviated to
opcode.
```


## PDF page 854

```text
                                                                                     GLOSSARY       747
orthogonality A principle by which two variables or dimensions are independent of one another. In
the context of an instruction set, the term is generally used to indicate that other elements of an in-
struction (address mode, number of operands, length of operand) are independent of (not determined
by) opcode.

page In a virtual storage system, a fixed-length block that has a virtual address and that is transferred
as a unit between real storage and auxiliary storage.

page fault Occurs when the page containing a referenced word is not in main memory. This causes an
interrupt and requires the operating system to bring in the needed page.

page frame An area of main storage used to hold a page.

parity Bit A binary digit appended to a group of binary digits to make the sum of all the digits either
always odd (odd parity) or always even (even parity).

peripheral equipment In a computer system, with respect to a particular processing unit, any equipment
that provides the processing unit with outside communication. Synonymous with peripheral device.

pipeline A processor organization in which the processor consists of a number of stages, allowing
multiple instructions to be executed concurrently.

predicated execution A mechanism that supports the conditional execution of individual instruc-
tions. This makes it possible to execute speculatively both branches of a branch instruction and retain
the results of the branch that is ultimately taken.

process A program in execution. A process is controlled and scheduled by the operating system.

process control block The manifestation of a process in an operating system. It is a data structure
containing information about the characteristics and state of the process.

processor In a computer, a functional unit that interprets and executes instructions. A processor con-
sists of at least an instruction control unit and an arithmetic unit.

processor cycle time The time required for the shortest well-defined CPU micro-operation. It is the
basic unit of time for measuring all CPU actions. Synonymous with machine cycle time.

program counter    Instruction address register.

programmable logic array (PLA) An array of gates whose interconnections can be programmed to
perform a specific logical function.

programmable read-only memory (PROM) Semiconductor memory whose contents may be set only
once. The writing process is performed electrically and may be performed by the user at a time later
than original chip fabrication.

programmed I/O A form of I/O in which the CPU issues an I/O command to an I/O module and must
then wait for the operation to be complete before proceeding.

program status word (PSW) An area in storage used to indicate the order in which instructions are
executed, and to hold and indicate the status of the computer system. Synonymous with processor sta-
tus word.

random-access memory (RAM) Memory in which each addressable location has a unique addressing
mechanism. The time to access a given location is independent of the sequence of prior access.
```


## PDF page 855

```text
748    GLOSSARY

read-only memory (ROM) Semiconductor memory whose contents cannot be altered, except by
destroying the storage unit. Nonerasable memory.

redundant array of independent disks (RAID) A disk array in which part of the physical storage ca-
pacity is used to store redundant information about user data stored on the remainder of the storage
capacity. The redundant information enables regeneration of user data in the event that one of the
array’s member disks or the access path to it fails.

registers High-speed memory internal to the CPU. Some registers are user visible; that is, available to
the programmer via the machine instruction set. Other registers are used only by the CPU, for control
purposes.

scalar A quantity characterized by a single value.

secondary memory Memory located outside the computer system itself; that is, it cannot be
processed directly by the processor. It must first be copied into main memory. Examples include disk
and tape.

selector channel An I/O channel designed to operate with only one I/O device at a time. Once the
I/O device is selected, a complete record is transferred one byte at a time. Contrast with block multi-
plexor channel, multiplexor channel.

semiconductor A solid crystalline substance, such as silicon or germanium, whose electrical conduc-
tivity is intermediate between insulators and good conductors. Used to fabricate transistors and solid-
state components.

sequential circuit A digital logic circuit whose output depends on the current input plus the state of
the circuit. Sequential circuits thus possess the attribute of memory.

sign–magnitude representation Used to represent binary integers. In an N-bit word, the leftmost bit
is the sign (0 = positive, 1 = negative) and the remaining N - 1 bits comprise the magnitude of the
number.

solid-state component A component whose operation depends on the control of electric or magnetic
phenomena in solids (e.g., transistor crystal diode, ferrite core).

speculative execution The execution of instructions along one path of a branch. If it later turns out
that this branch was not taken, then the results of the speculative execution are discarded.

stack An ordered list in which items are appended to and deleted from the same end of the list,
known as the top. That is, the next item appended to the list is put on the top, and the next item to be
removed from the list is the item that has been in the list the shortest time. This method is characterized
as last-in-first-out.

static RAM A RAM whose cells are implemented using flip-flops. A static RAM will hold its data as
long as power is supplied to it; no periodic refresh is required.

superpipelined processor A processor design in which the instruction pipeline consists of many very
small stages, so that more than one pipeline stage can be executed during one clock cycle and so that a
large number of instructions may be in the pipeline at the same time.

superscalar processor A processor design that includes multiple-instruction pipelines, so that more
than one instruction can be executing in the same pipeline stage simultaneously.
```


## PDF page 856

```text
                                                                                    GLOSSARY       749
symmetric multiprocessing (SMP) A form of multiprocessing that allows the operating system to
execute on any available processor or on several available processors simultaneously.

synchronous timing A technique in which the occurrence of events on a bus is determined by a clock.
The clock defines equal-width time slots, and events begin only at the beginning of a time slot.

system bus A bus used to interconnect major computer components (CPU, memory, I/O).

truth table A table that describes a logic function by listing all possible combinations of input values
and indicating, for each combination, the output value.

twos complement representation Used to represent binary integers. A positive integer is represented
as in sign magnitude. A negative number is represented by taking the Boolean complement of each bit
of the corresponding positive number, then adding 1 to the resulting bit pattern viewed as an unsigned
integer.

unary operator   An operator that represents an operation on one and only one operand.

unconditional jump A jump that takes place whenever the instruction that specified it is executed.

uniprocessing Sequential execution of instructions by a processing unit, or independent use of a pro-
cessing unit in a multiprocessing system.

user-visible registers CPU registers that may be referenced by the programmer. The instruction-set
format allows one or more registers to be specified as operands or addresses of operands.

vector A quantity usually characterized by an ordered set of scalars.

very long instruction word (VLIW) Refers to the use of instructions that contain multiple operations.
In effect, multiple instructions are contained in a single word. Typically, a VLIW is constructed by the
compiler, which places operations that may be executed in parallel in the same word.

virtual storage The storage space that may be regarded as addressable main storage by the user of a
computer system in which virtual addresses are mapped into real addresses. The size of virtual storage
is limited by the addressing scheme of the computer system and by the amount of auxiliary storage
available, and not by the actual number of main storage locations.

volatile memory A memory in which a constant electrical power source is required to maintain the
contents of memory. If the power is switched off, the stored information is lost.

word An ordered set of bytes or bits that is the normal unit in which information may be stored,
transmitted, or operated on within a given computer. Typically, if a processor has a fixed-length
instruction set, then the instruction length equals the word length.
```
