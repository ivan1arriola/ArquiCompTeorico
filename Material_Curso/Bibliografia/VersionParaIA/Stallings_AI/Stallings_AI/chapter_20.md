# Digital Logic

Source: William Stallings, Computer Organization and Architecture, 8th edition (2010).


## PDF page 771

```text
                                        CHAPTER

DIGITAL LOGIC
  20.1 Boolean Algebra
  20.2 Gates
  20.3 Combinational Circuits
               Implementation of Boolean Functions
               Multiplexers
               Decoders
               Read-Only Memory
               Adders
  20.4 Sequential Circuits
               Flip-Flops
               Registers
               Counters
  20.5 Programmable Logic Devices
               Programmable Logic Array
               Field-Programmable Gate Array
  20.6 Recommended Reading and Web Site
  20.7 Key Terms and Problems




                                                     20-1
```


## PDF page 772

```text
       The operation of the digital computer is based on the storage and processing of binary
       data. Throughout this book, we have assumed the existence of storage elements that
       can exist in one of two stable states and of circuits than can operate on binary data
       under the control of control signals to implement the various computer functions. In
       this appendix, we suggest how these storage elements and circuits can be implemented
       in digital logic, specifically with combinational and sequential circuits.The appendix be-
       gins with a brief review of Boolean algebra, which is the mathematical foundation of
       digital logic. Next, the concept of a gate is introduced. Finally, combinational and
       sequential circuits, which are constructed from gates, are described.



 20.1 BOOLEAN ALGEBRA

       The digital circuitry in digital computers and other digital systems is designed, and
       its behavior is analyzed, with the use of a mathematical discipline known as Boolean
       algebra. The name is in honor of an English mathematician George Boole, who pro-
       posed the basic principles of this algebra in 1854 in his treatise, An Investigation of
       the Laws of Thought on Which to Found the Mathematical Theories of Logic and
       Probabilities. In 1938, Claude Shannon, a research assistant in the Electrical Engi-
       neering Department at M.I.T., suggested that Boolean algebra could be used to
       solve problems in relay-switching circuit design [SHAN38].1 Shannon’s techniques
       were subsequently used in the analysis and design of electronic digital circuits.
       Boolean algebra turns out to be a convenient tool in two areas:
           • Analysis: It is an economical way of describing the function of digital circuitry.
           • Design: Given a desired function, Boolean algebra can be applied to develop a
             simplified implementation of that function.
             As with any algebra, Boolean algebra makes use of variables and operations.
       In this case, the variables and operations are logical variables and operations. Thus,
       a variable may take on the value 1 (TRUE) or 0 (FALSE). The basic logical opera-
       tions are AND, OR, and NOT, which are symbolically represented by dot, plus sign,
       and overbar:2
                                           A AND B = A # B
                                            A OR B = A + B
                                             NOT A = A
       The operation AND yields true (binary value 1) if and only if both of its operands are
       true. The operation OR yields true if either or both of its operands are true. The unary
       operation NOT inverts the value of its operand. For example, consider the equation
                                             D = A + (B # C)
       D is equal to 1 if A is 1 or if both B = 0 and C = 1. Otherwise D is equal to 0.

       1
        The paper is available at this book’s Web site.
       2
        Logical NOT is often indicated by an apostrophe: NOT A = A¿.
```


## PDF page 773

```text
Table 20.1 Boolean Operators
                           (a) Boolean Operators of Two Input Variables


                               #                                   #
               NOT P       P AND Q           P OR Q         P NAND Q              P NOR Q       P XOR Q
 P     Q        (P)         (P Q)           (P  Q)           (P Q)               (P + Q)        (P { Q)

 0     0          1            0               0                   1                   1             0
 0     1          1            0               1                   1                   0             1
 1     0          0            0               1                   1                   0             1
 1     1          0            1               1                   0                   0             0



                (b) Boolean Operators Extended to More than Two Inputs (A, B, . . .)

           Operation           Expression                              Output  1 if

     AND                  A#B# Á                   All of the set {A, B, ...} are 1.
     OR                   A + B + Á                Any of the set {A, B, ...} are 1.
     NAND                 A#B# Á                   Any of the set {A, B, ...} are 0.
     NOR                  A + B + Á                All of the set {A, B, ...} are 0.
     XOR                  A{B{ Á                   The set {A, B, ...} contains an odd number of ones.




             Several points concerning the notation are needed. In the absence of paren-
        theses, the AND operation takes precedence over the OR operation. Also, when no
        ambiguity will occur, the AND operation is represented by simple concatenation in-
        stead of the dot operator. Thus,
                             A + B # C = A + (B # C) = A + BC
        all mean: Take the AND of B and C; then take the OR of the result and A.
              Table 20.1a defines the basic logical operations in a form known as a truth
        table, which lists the value of an operation for every possible combination of values
        of operands. The table also lists three other useful operators: XOR, NAND, and
        NOR. The exclusive-or (XOR) of two logical operands is 1 if and only if exactly one
        of the operands has the value 1. The NAND function is the complement (NOT) of
        the AND function, and the NOR is the complement of OR:
                           A NAND B = NOT (A AND B) = AB
                           A NOR B = NOT (A OR B) = A + B
        As we shall see, these three new operations can be useful in implementing certain
        digital circuits.
              The logical operations, with the exception of NOT, can be generalized to more
        than two variables, as shown in Table 20.1b.
              Table 20.2 summarizes key identities of Boolean algebra. The equations have
        been arranged in two columns to show the complementary, or dual, nature of the AND
        and OR operations.There are two classes of identities: basic rules (or postulates), which
```


## PDF page 774

```text
Table 20.2 Basic Identities of Boolean Algebra

                                           Basic Postulates

 A#B = B#A                               A + B = B + A                       Commutative Laws
 A # (B + C) = (A # B) + (A # C)         A + (B # C) = (A + B) # (A + C)     Distributive Laws
 1#A = A                                 0 + A = A                           Identity Elements
 A# A = 0                                A + A = 1                           Inverse Elements

                                            Other Identities

 0#A = 0                                 1 + A = 1
 A#A = A                                 A + A = A
 A # (B # C) = (A # B) # C               A + (B + C) = (A + B) + C           Associative Laws
 A#B = A + B                             A + B = A#B                         DeMorgan’s Theorem




          are stated without proof, and other identities that can be derived from the basic postu-
          lates.The postulates define the way in which Boolean expressions are interpreted. One
          of the two distributive laws is worth noting because it differs from what we would find
          in ordinary algebra:
                                   A + (B # C) = (A + B) # (A + C)
          The two bottommost expressions are referred to as DeMorgan’s theorem. We can
          restate them as follows:
                                       A NOR B = A AND B
                                       A NAND B = A OR B
               The reader is invited to verify the expressions in Table 20.2 by substituting
          actual values (1s and 0s) for the variables A, B, and C.


  20.2 GATES

          The fundamental building block of all digital logic circuits is the gate. Logical func-
          tions are implemented by the interconnection of gates.
                 A gate is an electronic circuit that produces an output signal that is a simple
          Boolean operation on its input signals. The basic gates used in digital logic are AND,
          OR, NOT, NAND, NOR, and XOR. Figure 20.1 depicts these six gates. Each gate is
          defined in three ways: graphic symbol, algebraic notation, and truth table. The sym-
          bology used here and throughout the appendix is the IEEE standard, IEEE Std 91.
          Note that the inversion (NOT) operation is indicated by a circle.
                 Each gate shown in Figure 20.1 has one or two inputs and one output. Howev-
          er, as indicated in Table 20.1b, all of the gates except NOT can have more than two
          inputs. Thus, (X + Y + Z) can be implemented with a single OR gate with three in-
          puts. When one or more of the values at the input are changed, the correct output
          signal appears almost instantaneously, delayed only by the propagation time of
```


## PDF page 775

```text
                                                 Algebraic
           Name           Graphical Symbol                       Truth Table
                                                 Function
                                                                   A B       F
                      A                          FA•B             0 0       0
           AND                             F        or             0 1       0
                      B                                            1 0       0
                                                  F  AB
                                                                   1 1       1
                                                                   A B       F
                      A                                            0 0       0
            OR                             F     FAB             0 1       1
                      B                                            1 0       1
                                                                   1 1       1

                                                  FA              A     F
           NOT        A                F            or             0     1
                                                  F  A           1     0

                                                                   A B F
                      A                                            0 0 1
          NAND                             F      F  AB           0 1 1
                      B                                            1 0 1
                                                                   1 1 0
                                                                   A B F
                      A                                            0 0 1
           NOR                             F     FAB             0 1 0
                      B                                            1 0 0
                                                                   1 1 0
                                                                   A B F
                      A                                            0 0 0
           XOR                               F   FA丣B             0 1 1
                      B                                            1 0 1
                                                                   1 1 0

        Figure 20.1 Basic Logic Gates


signals through the gate (known as the gate delay). The significance of this delay is
discussed in Section 20.3. In some cases, a gate is implemented with two outputs, one
output being the negation of the other output.
      Here we introduce a common term: we say that to assert a signal is to cause
signal line to make a transition from its logically false (0) state to its logically true
(1) state. The true (1) state is either a high or low voltage state, depending on the
type of electronic circuitry.
      Typically, not all gate types are used in implementation. Design and fabrication
are simpler if only one or two types of gates are used. Thus, it is important to identify
functionally complete sets of gates.This means that any Boolean function can be imple-
mented using only the gates in the set. The following are functionally complete sets:
   • AND, OR, NOT
   • AND, NOT
   • OR, NOT
   • NAND
   • NOR
```


## PDF page 776

```text
                                     A                A




                            A                   A•B
                                                                  A•B
                            B




                                                A
                       A


                                                                  AB

                                                B
                       B

                       Figure 20.2   The Use of NAND Gates

            It should be clear that AND, OR, and NOT gates constitute a functionally
       complete set, because they represent the three operations of Boolean algebra. For
       the AND and NOT gates to form a functionally complete set, there must be a way to
       synthesize the OR operation from the AND and NOT operations. This can be done
       by applying DeMorgan’s theorem:
                                A + B = A#B
                     A OR B = NOT ((NOT A) AND (NOT B))
       Similarly, the OR and NOT operations are functionally complete because they can
       be used to synthesize the AND operation.
             Figure 20.2 shows how the AND, OR, and NOT functions can be implemented
       solely with NAND gates, and Figure 20.3 shows the same thing for NOR gates. For


                                     A                A




                             A              (A  B)
                                                                  AB
                             B




                                            A
                       A


                                                                  A•B

                                            B
                       B

                       Figure 20.3   The Use of NOR Gates
```


## PDF page 777

```text
   this reason, digital circuits can be, and frequently are, implemented solely with
   NAND gates or solely with NOR gates.
         With gates, we have reached the most primitive circuit level of computer hard-
   ware. An examination of the transistor combinations used to construct gates departs
   from that realm and enters the realm of electrical engineering. For our purposes,
   however, we are content to describe how gates can be used as building blocks to
   implement the essential logical circuits of a digital computer.


20.3 COMBINATIONAL CIRCUITS

   A combinational circuit is an interconnected set of gates whose output at any time is a
   function only of the input at that time.As with a single gate, the appearance of the input
   is followed almost immediately by the appearance of the output, with only gate delays.
          In general terms, a combinational circuit consists of n binary inputs and m bi-
   nary outputs. As with a gate, a combinational circuit can be defined in three ways:
      • Truth table: For each of the 2n possible combinations of input signals, the
        binary value of each of the m output signals is listed.
      • Graphical symbols: The interconnected layout of gates is depicted.
      • Boolean equations: Each output signal is expressed as a Boolean function of
        its input signals.

   Implementation of Boolean Functions
   Any Boolean function can be implemented in electronic form as a network of gates.
   For any given function, there are a number of alternative realizations. Consider the
   Boolean function represented by the truth table in Table 20.3.We can express this func-
   tion by simply itemizing the combinations of values of A, B, and C that cause F to be 1:
                            F = ABC + ABC + ABC                                       (20.1)
         There are three combinations of input values that cause F to be 1, and if any one
   of these combinations occurs, the result is 1. This form of expression, for self-evident



                     Table 20.3 A Boolean Function of Three Variables

                       A               B              C                 F

                       0               0               0                0
                       0               0               1                0
                       0               1               0                1
                       0               1               1                1
                       1               0               0                0
                       1               0               1                0
                       1               1               0                1
                       1               1               1                0
```


## PDF page 778

```text
                A           B          C




                                                                                   F




                Figure 20.4 Sum-of-Products Implementation of Table 20.3


       reasons, is known as the sum of products (SOP) form. Figure 20.4 shows a straightfor-
       ward implementation with AND, OR, and NOT gates.
             Another form can also be derived from the truth table. The SOP form expresses
       that the output is 1 if any of the input combinations that produce 1 is true. We can
       also say that the output is 1 if none of the input combinations that produce 0 is true.
       Thus,
                    F = 1A B C2 # 1A B C2 # 1A B C2 # 1A B C2 # 1ABC2
       This can be rewritten using a generalization of DeMorgan’s theorem:
                                (X # Y # Z) = X + Y + Z
       Thus,
F = 1A + B + C2 # 1A + B + C2 # 1A + B + C2 # 1A + B + C2 # 1A + B + C2                (20.2)
  = 1A + B + C2 # 1A + B + C2 # 1A + B + C2 # 1A + B + C2 # 1A + B + C2
       This is in the product of sums (POS) form, which is illustrated in Figure 20.5. For
       clarity, NOT gates are not shown. Rather, it is assumed that each input signal and its
       complement are available. This simplifies the logic diagram and makes the inputs to
       the gates more readily apparent.
             Thus, a Boolean function can be realized in either SOP or POS form. At this
       point, it would seem that the choice would depend on whether the truth table con-
       tains more 1s or 0s for the output function: The SOP has one term for each 1, and the
       POS has one term for each 0. However, there are other considerations:
          • It is often possible to derive a simpler Boolean expression from the truth table
            than either SOP or POS.
```


## PDF page 779

```text
                      A
                      B
                      C




                      A
                      B
                      C




                      A
                      B                                     F
                      C



                      A
                      B
                      C




                      A
                      B
                      C
                      Figure 20.5 Product-of-Sums
                      Implementation of Table 20.3


   • It may be preferable to implement the function with a single gate type
     (NAND or NOR).
     The significance of the first point is that, with a simpler Boolean expression,
fewer gates will be needed to implement the function. Three methods that can be
used to achieve simplification are
   • Algebraic simplification
   • Karnaugh maps
   • Quine–McKluskey tables

ALGEBRAIC SIMPLIFICATION Algebraic simplification involves the application of
the identities of Table 20.2 to reduce the Boolean expression to one with fewer ele-
ments. For example, consider again Equation (20.1). Some thought should convince
the reader that an equivalent expression is
                              F = AB + BC                                     (20.3)
Or, even simpler,
                              F = B(A + C)
This expression can be implemented as shown in Figure 20.6. The simplification of
Equation (20.1) was done essentially by observation. For more complex expressions,
some more systematic approach is needed.
```


## PDF page 780

```text
                                    A
                                    C




                                                                          F
                                                   B

                                    Figure 20.6 Simplified Implementa-
                                    tion of Table A.3


        KARNAUGH MAPS For purposes of simplification, the Karnaugh map is a conve-
        nient way of representing a Boolean function of a small number (up to four) of vari-
        ables. The map is an array of 2n squares, representing all possible combinations of
        values of n binary variables. Figure 20.7a shows the map of four squares for a func-
        tion of two variables. It is essential for later purposes to list the combinations in the
        order 00, 01, 11, 10. Because the squares corresponding to the combinations are to
        be used for recording information, the combinations are customarily written above
        the squares. In the case of three variables, the representation is an arrangement of
        eight squares (Figure 20.7b), with the values for one of the variables to the left and
        for the other two variables above the squares. For four variables, 16 squares are
        needed, with the arrangement indicated in Figure 20.7c.
              The map can be used to represent any Boolean function in the following way.
        Each square corresponds to a unique product in the sum-of-products form, with a 1
        value corresponding to the variable and a 0 value corresponding to the NOT of that


                                        AB                                BC

                               00 01 11 10                            00 01 11 10
                                    1        1                    0            1       1
                                                          A
                                                                  1                    1
                               (a) F  AB  AB
                                                           (b) F  ABC  ABC  ABC



                                        CD
                                                                                   C
                               00 01 11 10
                          00             1
                          01
                     AB                                                                    B
                          11    1
                                                              A
                          10        1

                                                                          D
                      (c) F  ABCD  ABCD  ABCD
                                                           (d) Simplified labeling of map
                     Figure 20.7 The Use of Karnaugh Maps to Represent Boolean
                     Functions
```


## PDF page 781

```text
variable. Thus, the product AB corresponds to the fourth square in Figure 20.7a. For
each such product in the function, 1 is placed in the corresponding square. Thus, for
the two-variable example, the map corresponds to AB + AB. Given the truth table
of a Boolean function, it is an easy matter to construct the map: for each combina-
tion of values of variables that produce a result of 1 in the truth table, fill in the cor-
responding square of the map with 1. Figure 20.7b shows the result for the truth
table of Table 20.3. To convert from a Boolean expression to a map, it is first neces-
sary to put the expression into what is referred to as canonical form: each term in
the expression must contain each variable. So, for example, if we have Equation
(20.3), we must first expand it into the full form of Equation (20.1) and then convert
this to a map.
      The labeling used in Figure 20.7d emphasizes the relationship between vari-
ables and the rows and columns of the map. Here the two rows embraced by the
symbol A are those in which the variable A has the value 1; the rows not embraced
by the symbol A are those in which A is 0; similarly for B, C, and D.
      Once the map of a function is created, we can often write a simple algebraic
expression for it by noting the arrangement of the 1s on the map. The principle is as
follows. Any two squares that are adjacent differ in only one of the variables. If two
adjacent squares both have an entry of one, then the corresponding product terms
differ in only one variable. In such a case, the two terms can be merged by eliminat-
ing that variable. For example, in Figure 20.8a, the two adjacent squares correspond
to the two terms ABCD and ABCD. Thus, the function expressed is
                          ABCD + ABCD = ABD
       This process can be extended in several ways. First, the concept of adjacency
can be extended to include wrapping around the edge of the map. Thus, the top
square of a column is adjacent to the bottom square, and the leftmost square of a
row is adjacent to the rightmost square. These conditions are illustrated in Figures
20.8b and c. Second, we can group not just 2 squares but 2n adjacent squares (that is,
2, 4, 8, etc.). The next three examples in Figure 20.8 show groupings of 4 squares.
Note that in this case, two of the variables can be eliminated. The last three exam-
ples show groupings of 8 squares, which allow three variables to be eliminated.
       We can summarize the rules for simplification as follows:
  1. Among the marked squares (squares with a 1), find those that belong to a
     unique largest block of 1, 2, 4, or 8 and circle those blocks.
  2. Select additional blocks of marked squares that are as large as possible and as
     few in number as possible, but include every marked square at least once. The
     results may not be unique in some cases. For example, if a marked square com-
     bines with exactly two other squares, and there is no fourth marked square to
     complete a larger group, then there is a choice to be made as two which of the
     two groupings to choose. When you are circling groups, you are allowed to use
     the same 1 value more than once.
  3. Continue to draw loops around single marked squares, or pairs of adjacent
     marked squares, or groups of four, eight, and so on in such a way that every
     marked square belongs to at least one loop; then use as few of these blocks as
     possible to include all marked squares.
```


## PDF page 782

```text
                              CD                              CD                              CD
                    00   01     11   10             00   01     11   10             00   01     11    10

               00                              00        1                     00

               01        1      1              01                              01   1                 1
          AB                              AB                              AB
               11                              11                              11

               10                              10        1                     10

                         (a) ABD                         (b) BCD                         (b) ABD

                              CD                              CD                              CD
                    00   01     11   10             00   01     11   10             00   01     11    10

               00   1    1      1    1         00                              00

               01                              01   1    1                     01   1                 1
          AB                              AB                              AB
               11                              11   1    1                     11   1                 1

               10                              10                              10

                         (d) AB                          (e) BC                          (f) BD

                              CD                              CD                              CD
                    00   01     11   10             00   01     11   10             00   01     11    10

               00   1    1      1    1         00   1                1         00                 1   1

               01   1    1      1    1         01   1                1         01                 1   1
          AB                              AB                              AB
               11                              11   1                1         11                 1   1

               10                              10   1                1         10                 1   1

                          (g) A                           (h) D                           (i) C

          Figure 20.8 The Use of Karnaugh Maps




              Figure 20.9a, based on Table 20.3, illustrates the simplification process. If any
        isolated 1s remain after the groupings, then each of these is circled as a group of 1s.
        Finally, before going from the map to a simplified Boolean expression, any group of
        1s that is completely overlapped by other groups can be eliminated. This is shown in
        Figure 20.9b. In this case, the horizontal group is redundant and may be ignored in
        creating the Boolean expression.
              One additional feature of Karnaugh maps needs to be mentioned. In some
        cases, certain combinations of values of variables never occur, and therefore the cor-
        responding output never occurs. These are referred to as “don’t care” conditions.
        For each such condition, the letter “d” is entered into the corresponding square of
        the map. In doing the grouping and simplification, each “d” can be treated as a 1 or 0,
        whichever leads to the simplest expression.
```


## PDF page 783

```text
                                                   BC

                                         00   01    11       10

                                   0                    1    1
                               A
                                   1                         1

                                          (a) F  AB  BC

                                                   CD

                                         00   01        11   10

                                   00

                                   01          1
                              AB
                                   11          1        1

                                   10                   1

                                         (b) F  BCD  ACD

                           Figure 20.9    Overlapping Groups



       An example, presented in [HAYE98], illustrates the points we have been dis-
cussing. We would like to develop the Boolean expressions for a circuit that adds 1 to a
packed decimal digit. Recall from Section 9.2 that with packed decimal, each decimal
digit is represented by a 4-bit code, in the obvious way. Thus, 0 = 0000, 1 = 0001, Á,
8 = 1000, and 9 = 1001. The remaining 4-bit values, from 1010 to 1111, are not
used. This code is also referred to as Binary Coded Decimal (BCD).
       Table 20.4 shows the truth table for producing a 4-bit result that is one more
than a 4-bit BCD input. The addition is modulo 10. Thus, 9 + 1 = 0. Also, note that
six of the input codes produce “don’t care” results, because those are not valid BCD
inputs. Figure 20.10 shows the resulting Karnaugh maps for each of the output vari-
ables. The d squares are used to achieve the best possible groupings.
THE QUINE–McKLUSKEY METHOD For more than four variables, the Karnaugh
map method becomes increasingly cumbersome. With five variables, two 16 * 16
maps are needed, with one map considered to be on top of the other in three di-
mensions to achieve adjacency. Six variables require the use of four 16 * 16 tables
in four dimensions! An alternative approach is a tabular technique, referred to as
the Quine–McKluskey method. The method is suitable for programming on a com-
puter to give an automatic tool for producing minimized Boolean expressions.
      The method is best explained by means of an example. Consider the following
expression:

 ABCD + ABCD + ABC D + ABCD + ABCD + ABCD + ABCD + A B CD

Let us assume that this expression was derived from a truth table. We would like to
produce a minimal expression suitable for implementation with gates.
```


## PDF page 784

```text
Table 20.4 Truth Table for the One-Digit Packed Decimal Incrementer

                              Input                                                                 Output
 Number          A        B           C            D           Number              W            X            Y   Z

     0           0        0           0                0         1                  0           0            0   1
     1           0        0           0                1         2                  0           0            1   0
     2           0        0           1                0         3                  0           0            1   1
     3           0        0           1                1         4                  0           1            0   0
     4           0        1           0                0         5                  0           1            0   1
     5           0        1           0                1         6                  0           1            1   0
     6           0        1           1                0         7                  0           1            1   1
     7           0        1           1                1         8                  1           0            0   0
     8           1        0           0                0         9                  1           0            0   1
     9           1        0           0                1         0                  0           0            0   0
                 1        0           1                0                            d           d            d   d
                 1        0           1                1                            d           d            d   d
   Don’t
   care          1        1           0                0                            d           d            d   d
 condition       1        1           0                1                            d           d            d   d
                 1        1           1                0                            d           d            d   d
                 1        1           1                1                            d           d            d   d


                 The first step is to construct a table in which each row corresponds to one of the
         product terms of the expression. The terms are grouped according to the number of
         complemented variables. That is, we start with the term with no complements, if it ex-
         ists, then all terms with one complement, and so on. Table 20.5 shows the list for our
         example expression, with horizontal lines used to indicate the grouping. For clarity,

                                                  CD                               CD
                                      00 01 11 10                         00 01 11 10
                                 00                                  00                 1
                                 01                    1             01   1    1            1
                           AB                                   AB
                                 11       d   d        d   d         11   d     d       d   d
                                 10       1            d   d         10                 d   d

                                  (a) W  AD  ABCD                  (b) X  BD  BC  BCD

                                          CD                                   CD
                                      00 01 11 10                         00 01 11 10
                                 00           1            1         00   1                 1
                                 01           1                      01   1                 1
                           AB                                   AB
                                 11       d   d        d   d         11   d    d        d   d
                                 10                    d   d         10   1             d   d

                                  (c) Y  ACD  ACD                           (d) Z  D
                           Figure 20.10 Karnaugh Maps for the Incrementer
```


## PDF page 785

```text
Table 20.5 First Stage of Quine-McKluskey Method
(for F = ABCD + ABCD + ABC D + ABCD + ABCD + ABCD + ABCD + A B CD)

 Product Term           Index             A             B            C             D

   A B CD                  1              0             0            0             1            ✓
   ABCD                    5              0             1            0             1            ✓
   ABCD                    6              0             1            1             0            ✓
   ABC D                  12              1             1            0             0            ✓
   ABCD                    7              0             1            1             1            ✓
   ABCD                   11              1             0            1             1            ✓
   ABCD                   13              1             1            0             1            ✓
   ABCD                   15              1             1            1             1            ✓



       each term is represented by a 1 for each uncomplemented variable and a 0 for each
       complemented variable.Thus, we group terms according to the number of 1s they con-
       tain. The index column is simply the decimal equivalent and is useful in what follows.
              The next step is to find all pairs of terms that differ in only one variable, that is,
       all pairs of terms that are the same except that one variable is 0 in one of the terms
       and 1 in the other. Because of the way in which we have grouped the terms, we can
       do this by starting with the first group and comparing each term of the first group
       with every term of the second group. Then compare each term of the second group
       with all of the terms of the third group, and so on. Whenever a match is found, place
       a check next to each term, combine the pair by eliminating the variable that differs
       in the two terms, and add that to a new list. Thus, for example, the terms ABCD and
       ABCD are combined to produce ABC. This process continues until the entire origi-
       nal table has been examined. The result is a new table with the following entries:
             A CD       ABC        ABD 冑
                        BCD冑       ACD
                        ABC        BCD 冑
                        ABD冑
              The new table is organized into groups, as indicated, in the same fashion as the
       first table. The second table is then processed in the same manner as the first. That is,
       terms that differ in only one variable are checked and a new term produced for a third
       table. In this example, the third table that is produced contains only one term: BD.
              In general, the process would proceed through successive tables until a table
       with no matches was produced. In this case, this has involved three tables.
              Once the process just described is completed, we have eliminated many of the
       possible terms of the expression.Those terms that have not been eliminated are used to
       construct a matrix, as illustrated in Table 20.6. Each row of the matrix corresponds to
       one of the terms that have not been eliminated (has no check) in any of the tables used
       so far. Each column corresponds to one of the terms in the original expression. An X is
       placed at each intersection of a row and a column such that the row element is “com-
       patible” with the column element. That is, the variables present in the row element
       have the same value as the variables present in the column element. Next, circle each X
```


## PDF page 786

```text
Table 20.6 Last Stage of Quine-McKluskey Method
(for F = ABCD + ABCD + ABC D + ABCD + ABCD + ABCD + ABCD + A B CD)

          ABCD       ABCD       ABC D      ABCD       ABCD      ABCD       ABCD       A B CD

  BD        X          X                                X                     X

 A CD                                                                       冷 X 冷        䊟

 ABC                                                  冷 X 冷       䊟

 ABC                 冷 X 冷        䊟

 ACD       冷 X 冷                             䊟



        that is alone in a column.Then place a square around each X in any row in which there
        is a circled X. If every column now has either a squared or a circled X, then we are
        done, and those row elements whose Xs have been marked constitute the minimal
        expression. Thus, in our example, the final expression is
                                  ABC + ACD + ABC + A CD
              In cases in which some columns have neither a circle nor a square, additional
        processing is required. Essentially, we keep adding row elements until all columns
        are covered.
              Let us summarize the Quine–McKluskey method to try to justify intuitively
        why it works. The first phase of the operation is reasonably straightforward. The
        process eliminates unneeded variables in product terms. Thus, the expression
        ABC + ABC is equivalent to AB, because
                                ABC + ABC = AB(C + C) = AB
              After the elimination of variables, we are left with an expression that is clearly
        equivalent to the original expression. However, there may be redundant terms in
        this expression, just as we found redundant groupings in Karnaugh maps. The matrix
        layout assures that each term in the original expression is covered and does so in a
        way that minimizes the number of terms in the final expression.
        NAND AND NOR IMPLEMENTATIONS Another consideration in the implementa-
        tion of Boolean functions concerns the types of gates used. It is sometimes desirable to
        implement a Boolean function solely with NAND gates or solely with NOR gates. Al-
        though this may not be the minimum-gate implementation, it has the advantage of reg-
        ularity, which can simplify the manufacturing process. Consider again Equation (20.3):
                                           F = B(A + C)
        Because the complement of the complement of a value is just the original value,
                                  F = B(A + C) = (AB) + (BC)
        Applying DeMorgan’s theorem,
                                          F = (AB) # (BC )
        which has three NAND forms, as illustrated in Figure 20.11.
```


## PDF page 787

```text
                       A
                       B


                                                                 F

                       B
                       C

                       Figure 20.11 NAND Implementation of
                       Table 20.3


Multiplexers
The multiplexer connects multiple inputs to a single output. At any time, one of the
inputs is selected to be passed to the output. A general block diagram representa-
tion is shown in Figure 20.12. This represents a 4-to-1 multiplexer. There are four
input lines, labeled D0, D1, D2, and D3. One of these lines is selected to provide the
output signal F. To select one of the four possible inputs, a 2-bit selection code is
needed, and this is implemented as two select lines labeled S1 and S2.
       An example 4-to-1 multiplexer is defined by the truth table in Table 20.7. This
is a simplified form of a truth table. Instead of showing all possible combinations of
input variables, it shows the output as data from line D0, D1, D2, or D3. Figure
20.13 shows an implementation using AND, OR, and NOT gates. S1 and S2 are con-
nected to the AND gates in such a way that, for any combination of S1 and S2,
three of the AND gates will output 0. The fourth AND gate will output the value of
the selected line, which is either 0 or 1. Thus, three of the inputs to the OR gate are
always 0, and the output of the OR gate will equal the value of the selected input
gate. Using this regular organization, it is easy to construct multiplexers of size
8-to-1, 16-to-1, and so on.
       Multiplexers are used in digital circuits to control signal and data routing. An
example is the loading of the program counter (PC). The value to be loaded into the
program counter may come from one of several different sources:
   • A binary counter, if the PC is to be incremented for the next instruction



                           D0

                           D1
                                          4-to-1
                                          MUX                F
                           D2

                           D3




                                         S2   S1
                           Figure 20.12 4-to-1 Multiplexer
                           Representation
```


## PDF page 788

```text
                           Table 20.7 4-to-1 Multiplexer Truth Table

                            S2                    S1                   F

                               0                  0                    D0
                               0                  1                    D1
                               1                  0                    D2
                               1                  1                    D3


           • The instruction register, if a branch instruction using a direct address has just
             been executed
           • The output of the ALU, if the branch instruction specifies the address using a
             displacement mode
        These various inputs could be connected to the input lines of a multiplexer, with the
        PC connected to the output line. The select lines determine which value is loaded
        into the PC. Because the PC contains multiple bits, multiple multiplexers are used,
        one per bit. Figure 20.14 illustrates this for 16-bit addresses.

        Decoders
        A decoder is a combinational circuit with a number of output lines, only one of
        which is asserted at any time, dependent on the pattern of input lines. In general, a


                          S2          S1




                     D0




                     D1

                                                                               F



                     D2




                     D3


                     Figure 20.13   Multiplexer Implementation
```


## PDF page 789

```text
              C0 IR0 ALU0                C1 IR1 ALU1                    C15 IR15 ALU15


     S2          4-to-1          S2         4-to-1          S2            4-to-1
     S1          MUX             S1         MUX             S1            MUX


                  PC0                        PC1                             PC15
     Figure 20.14 Multiplexer Input to Program Counter


decoder has n inputs and 2n outputs. Figure 20.15 shows a decoder with three inputs
and eight outputs.
      Decoders find many uses in digital computers. One example is address decod-
ing. Suppose we wish to construct a 1K-byte memory using four 256 * 8–bit RAM
chips. We want a single unified address space, which can be broken down as follows:

                                  Address            Chip
                                0000–00FF             0
                                0100–01FF             1
                                0200–02FF             2
                                0300–03FF             3


          A                                                       000
                                                                        D0

          B
                                                                  001
                                                                        D1

          C
                                                                  000
                                                                        D2



                                                                  011
                                                                        D3


                                                                  100
                                                                        D4


                                                                  101
                                                                        D5



                                                                  110
                                                                        D6


                                                                  111
                                                                        D7

          Figure 20.15 Decoder with 3 Inputs and 23  8 Outputs
```


## PDF page 790

```text
                        A0

                        A7


                                     256  8       256  8           256  8         256  8
                                      RAM           RAM               RAM             RAM


                         2-to-4        Enable          Enable            Enable           Enable
                        Decoder

                  A8

                  A9

                  Figure 20.16 Address Decoding


              Each chip requires 8 address lines, and these are supplied by the lower-order 8
        bits of the address. The higher-order 2 bits of the 10-bit address are used to select
        one of the four RAM chips. For this purpose, a 2-to-4 decoder is used whose output
        enables one of the four chips, as shown in Figure 20.16.
              With an additional input line, a decoder can be used as a demultiplexer. The
        demultiplexer performs the inverse function of a multiplexer; it connects a single
        input to one of several outputs. This is shown in Figure 20.17. As before, n inputs are
        decoded to produce a single one of 2n outputs. All of the 2n output lines are ANDed
        with a data input line. Thus, the n inputs act as an address to select a particular out-
        put line, and the value on the data input line (0 or 1) is routed to that output line.
              The configuration in Figure 20.17 can be viewed in another way. Change the
        label on the new line from Data Input to Enable. This allows for the control of the
        timing of the decoder. The decoded output appears only when the encoded input is
        present and the enable line has a value of 1.

        Read-Only Memory
        Combinational circuits are often referred to as “memoryless” circuits, because their
        output depends only on their current input and no history of prior inputs is retained.




                       N-bit
                       destination
                       address                                                    2N outputs
                                                   N-to-2N decoder




                       Data input

                       Figure 20.17       Implementation of a Demultiplexer Using
                       a Decorder
```


## PDF page 791

```text
    Table 20.8 Truth Table for a ROM

                   Input                                       Output

     0         0           0        0            0         0            0      0
     0         0           0        1            0         0            0      1
     0         0           1        0            0         0            1      1
     0         0           1        1            0         0            1      0
     0         1           0        0            0         1            1      0
     0         1           0        1            0         1            1      1
     0         1           1        0            0         1            0      1
     0         1           1        1            0         1            0      0
     1         0           0        0            1         1            0      0
     1         0           0        1            1         1            0      1
     1         0           1        0            1         1            1      1
     1         0           1        1            1         1            1      0
     1         1           0        0            1         0            1      0
     1         1           0        1            1         0            1      1
     1         1           1        0            1         0            0      1
     1         1           1        1            1         0            0      0




However, there is one sort of memory that is implemented with combinational cir-
cuits, namely read-only memory (ROM).
       Recall that a ROM is a memory unit that performs only the read operation.
This implies that the binary information stored in a ROM is permanent and was cre-
ated during the fabrication process. Thus, a given input to the ROM (address lines)
always produces the same output (data lines). Because the outputs are a function
only of the present inputs, the ROM is in fact a combinational circuit.
       A ROM can be implemented with a decoder and a set of OR gates. As an ex-
ample, consider Table 20.8. This can be viewed as a truth table with four inputs and
four outputs. For each of the 16 possible input values, the corresponding set of val-
ues of the outputs is shown. It can also be viewed as defining the contents of a 64-bit
ROM consisting of 16 words of 4 bits each. The four inputs specify an address, and
the four outputs specify the contents of the location specified by the address. Figure
20.18 shows how this memory could be implemented using a 4-to-16 decoder and
four OR gates. As with the PLA, a regular organization is used, and the intercon-
nections are made to reflect the desired result.


Adders
So far, we have seen how interconnected gates can be used to implement such func-
tions as the routing of signals, decoding, and ROM. One essential area not yet
addressed is that of arithmetic. In this brief overview, we will content ourselves with
looking at the addition function.
```


## PDF page 792

```text
                                   0000
                                   0001
                                   0010
                                   0011
                                   0100
                                   0101
        X1                         0110
                  Four-input
        X2                         0111
                  sixteen-
                  output           1000
        X3
                  decoder          1001
        X4
                                   1010
                                   1011
                                   1100
                                   1101
                                   1110
                                   1111




                                               Z1               Z2              Z3              Z4

        Figure 20.18 A 64-Bit ROM

              Binary addition differs from Boolean algebra in that the result includes a carry
        term. Thus,

                                          0             0            1              1
                                      + 0             + 1        + 0           + 1
                                        0               1          1            10

        However, addition can still be dealt with in Boolean terms. In Table 20.9a, we show the
        logic for adding two input bits to produce a 1-bit sum and a carry bit. This truth table

        Table 20.9 Binary Addition Truth Tables

               (a) Single-Bit Addition                               (b) Addition with Carry Input

         A       B         Sum                Carry     Cin           A         B         Sum        Cout

         0        0            0                0           0          0        0          0          0
         0        1            1                0           0          0        1          1          0
         1        0            1                0           0          1        0          1          0
         1        1            0                1           0          1        1          0          1
                                                            1          0        0          1          0
                                                            1          0        1          0          1
                                                            1          1        0          0          1
                                                            1          1        1          1          1
```


## PDF page 793

```text
                  A3        B3              A2        B2              A1        B1                 A0        B0


Overflow
             C3                  Cin   C2                  Cin   C1                  Cin      C0                  Cin      0
signal




                       S3                        S2                        S1                           S0
Figure 20.19 4-Bit Adder



could easily be implemented in digital logic. However, we are not interested in per-
forming addition on just a single pair of bits. Rather, we wish to add two n-bit num-
bers. This can be done by putting together a set of adders so that the carry from one
adder is provided as input to the next. A 4-bit adder is depicted in Figure 20.19.
      For a multiple-bit adder to work, each of the single-bit adders must have three
inputs, including the carry from the next-lower-order adder. The revised truth table
appears in Table 20.9b. The two outputs can be expressed:
                             Sum = A BC + ABC + ABC + ABC
                            Carry = AB + AC + BC
Figure 20.20 is an implementation using AND, OR, and NOT gates.


                             A
                             B
                             C

                             A
                             B
                             C
                                                                                      Sum
                             A
                             B
                             C

                             A
                             B
                             C

                             A
                             B


                             A
                                                                                      Carry
                             C


                             B
                             C

                             Figure 20.20        Implementation of an Adder
```


## PDF page 794

```text
                 A31 B31    A24 B24      A23 B23      A16 B16      A15 B15       A8 B8         A7 B7      A0 B0


                         8-bit         C23         8-bit         C15         8-bit        C7          8-bit
         Cout                                                                                                       Cin
                         adder                     adder                     adder                    adder


                   S31           S24         S23           S16         S15           S8          S7           S0
         Figure 20.21 Construction of a 32-Bit Adder Using 8-Bit Adders


              Thus we have the necessary logic to implement a multiple-bit adder such as
        shown in Figure 20.21. Note that because the output from each adder depends on
        the carry from the previous adder, there is an increasing delay from the least significant
        to the most significant bit. Each single-bit adder experiences a certain amount of
        gate delay, and this gate delay accumulates. For larger adders, the accumulated delay
        can become unacceptably high.
              If the carry values could be determined without having to ripple through all
        the previous stages, then each single-bit adder could function independently, and
        delay would not accumulate. This can be achieved with an approach known as carry
        lookahead. Let us look again at the 4-bit adder to explain this approach.
              We would like to come up with an expression that specifies the carry input to
        any stage of the adder without reference to previous carry values. We have
                                                 C0 = A0B0                                                         (20.4)
                                        C1 = A1B1 + A1A0B0 + B1A0B0                                                (20.5)
        Following the same procedure, we get
                    C2 = A2B2 + A2A1B1 + A2A1A0B0 + A2B1A0B0 + B2A1B1
                                  + B2A1A0B0 + B2B1A0B0
        This process can be repeated for arbitrarily long adders. Each carry term can be ex-
        pressed in SOP form as a function only of the original inputs, with no dependence
        on the carries. Thus, only two levels of gate delay occur regardless of the length of
        the adder.
              For long numbers, this approach becomes excessively complicated. Evaluating
        the expression for the most significant bit of an n-bit adder requires an OR gate
        with n - 1 inputs and n AND gates with from 2 to n + 1 inputs. Accordingly, full
        carry lookahead is typically done only 4 to 8 bits at a time. Figure 20.21 shows how a
        32-bit adder can be constructed out of four 8-bit adders. In this case, the carry must
        ripple through the four 8-bit adders, but this will be substantially quicker than a
        ripple through thirty-two 1-bit adders.


 20.4 SEQUENTIAL CIRCUITS

        Combinational circuits implement the essential functions of a digital computer.
        However, except for the special case of ROM, they provide no memory or state in-
        formation, elements also essential to the operation of a digital computer. For the
```


## PDF page 795

```text
latter purposes, a more complex form of digital logic circuit is used: the sequential
circuit. The current output of a sequential circuit depends not only on the current
input, but also on the past history of inputs. Another and generally more useful way
to view it is that the current output of a sequential circuit depends on the current
input and the current state of that circuit.
       In this section, we examine some simple but useful examples of sequential cir-
cuits. As will be seen, the sequential circuit makes use of combinational circuits.

Flip-Flops
The simplest form of sequential circuit is the flip-flop. There are a variety of flip-
flops, all of which share two properties:
   • The flip-flop is a bistable device. It exists in one of two states and, in the absence
     of input, remains in that state. Thus, the flip-flop can function as a 1-bit memory.
   • The flip-flop has two outputs, which are always the complements of each other.
     These are generally labeled Q and Q.
THE S–R LATCH Figure 20.22 shows a common configuration known as the S–R
flip-flop or S–R latch. The circuit has two inputs, S (Set) and R (Reset), and two out-
puts, Q and Q, and consists of two NOR gates connected in a feedback arrangement.
       First, let us show that the circuit is bistable. Assume that both S and R are 0
and that Q is 0. The inputs to the lower NOR gate are Q = 0 and S = 0. Thus, the
output Q = 1 means that the inputs to the upper NOR gate are Q = 1 and R = 0,
which has the output Q = 0. Thus, the state of the circuit is internally consistent and
remains stable as long as S = R = 0. A similar line of reasoning shows that the state
Q = 1, Q = 0 is also stable for R = S = 0.
       Thus, this circuit can function as a 1-bit memory. We can view the output Q as
the “value” of the bit. The inputs S and R serve to write the values 1 and 0, respec-
tively, into memory. To see this, consider the state Q = 0, Q = 1, S = 0, R = 0. Sup-
pose that S changes to the value 1. Now the inputs to the lower NOR gate are S = 1,
Q = 0. After some time delay ¢t, the output of the lower NOR gate will be Q = 0


                         R
                                                                   Q




                                                                   Q
                     S

                     Figure 20.22 The S–R Latch Implemented
                     with NOR Gates
```


## PDF page 796

```text
                    1
                S
                    0


                    1
                R
                    0

                                                                                            t
                    1
                                         2t                        t
                Q
                    0


                    1
                                    t                                   2t
                Q
                    0
                Figure 20.23 NOR S–R Latch timing Diagram


        (see Figure 20.23). So, at this point in time, the inputs to the upper NOR gate be-
        come R = 0, Q = 0. After another gate delay of ¢t, the output Q becomes 1. This is
        again a stable state. The inputs to the lower gate are now S = 1, Q = 1, which main-
        tain the output Q = 0. As long as S = 1 and R = 0, the outputs will remain Q = 1,
        Q = 0. Furthermore, if S returns to 0, the outputs will remain unchanged.
              The R output performs the opposite function. When R goes to 1, it forces
        Q = 0, Q = 1 regardless of the previous state of Q and Q. Again, a time delay of
        2¢t occurs before the final state is established (Figure 20.23).
              The S–R latch can be defined with a table similar to a truth table, called a
        characteristic table, which shows the next state or states of a sequential circuit as a func-
        tion of current states and inputs. In the case of the S–R latch, the state can be defined
        by the value of Q. Table 20.10a shows the resulting characteristic table. Observe that
        the inputs S = 1, R = 1 are not allowed, because these would produce an inconsistent
        output (both Q and Q equal 0).The table can be expressed more compactly, as in Table
        20.10b. An illustration of the behavior of the S–R latch is shown in Table 20.10c.
        CLOCKED S–R FLIP-FLOP The output of the S–R latch changes, after a brief time
        delay, in response to a change in the input. This is referred to as asynchronous oper-
        ation. More typically, events in the digital computer are synchronized to a clock
        pulse, so that changes occur only when a clock pulse occurs. Figure 20.24 shows this
        arrangement. This device is referred to as a clocked S–R flip-flop. Note that the R
        and S inputs are passed to the NOR gates only during the clock pulse.
        D FLIP-FLOP One problem with S–R flip-flop is that the condition R = 1, S = 1
        must be avoided. One way to do this is to allow just a single input. The D flip-flop
        accomplishes this. Figure 20.25 shows a gate implementation and the characteristic
```


## PDF page 797

```text
Table 20.10 The S–R Latch

          (a) Characteristic Table                            (b) Simplified Characteristic Table
 Current             Current                 Next         S                 R                Qn  1
 Inputs               State                  State
                                                          0                 0                 Qn
   SR                  Qn                    Qn + 1       0                 1                    0
   00                  0                         0        1                 0                    1
   00                  1                         1        1                 1                 —
   01                  0                         0
   01                  1                         0
   10                  0                         1
   10                  1                         1
   11                  0                         —
   11                  1                         —



                                             (c) Response to Series of Inputs

   t             0              1            2        3        4        5       6        7           8     9
   S             1              0            0        0        0        0       0        0           1     0
   R             0              0            0        1        0        0       1        0           0     0
 Qn  1          1              1            1        0        0        0       0        0           1     1




                            R
                                                                                             Q



                 Clock



                                                                                             Q
                           S

                 Figure 20.24               Clocked S–R Flip Flop



                                                                                             Q



                                    Clock



                                                                                             Q
                 D

                 Figure 20.25 D Flip Flop
```


## PDF page 798

```text
                                K                                               Q




                        Clock




                                J                                               Q



                        Figure 20.26 J–K Flip Flop



        table of the D flip-flop. By using an inverter, the nonclock inputs to the two AND
        gates are guaranteed to be the opposite of each other.
              The D flip-flop is sometimes referred to as the data flip-flop because it is, in
        effect, storage for one bit of data. The output of the D flip-flop is always equal to the
        most recent value applied to the input. Hence, it remembers and produces the last
        input. It is also referred to as the delay flip-flop, because it delays a 0 or 1 applied to
        its input for a single clock pulse. We can capture the logic of the D flip-flop in the
        following truth table:

                                               D     Qn  1
                                                0      0
                                                1      1

        J–K FLIP-FLOP Another useful flip-flop is the J–K flip-flop. Like the S–R flip-flop,
        it has two inputs. However, in this case all possible combinations of input values are
        valid. Figure 20.26 shows a gate implementation of the J–K flip-flop, and Figure
        20.27 shows its characteristic table (along with those for the S–R and D flip-flops).
        Note that the first three combinations are the same as for the S–R flip-flop. With no
        input asserted, the output is stable. If only the J input is asserted, the result is a set
        function, causing the output to be 1; if only the K in put is asserted, the result is a
        reset function, causing the output to be 0. When both J and K are 1, the function per-
        formed is referred to as the toggle function: the output is reversed. Thus, if Q is 1 and
        1 is applied to J and K, then Q becomes 0. The reader should verify that the imple-
        mentation of Figure 20.26 produces this characteristic function.

        Registers
        As an example of the use of flip-flops, let us first examine one of the essential ele-
        ments of the CPU: the register. As we know, a register is a digital circuit used within
        the CPU to store one or more bits of data. Two basic types of registers are common-
        ly used: parallel registers and shift registers.
        PARALLEL REGISTERS A parallel register consists of a set of 1-bit memories that
        can be read or written simultaneously. It is used to store data. The registers that we
        have discussed throughout this book are parallel registers.
```


## PDF page 799

```text
                               Name               Graphical Symbol                                   Truth Table


                                                         S          Q                          S         R         Qn1

                                                                                               0         0          Qn
                               S–R                           Ck                                0         1          0
                                                                                               1         0          1
                                                         R          Q                          1         1          –



                                                         J          Q                          J         K         Qn1

                                                                                               0         0          Qn
                               J–K                           Ck                                0         1          0
                                                                                               1         0          1
                                                         K          Q                          1         1          Qn



                                                         D          Q                                    D         Qn1

                                                                                                         0         0
                                D                            Ck                                          1         1


                                                                    Q


                          Figure 20.27           Basic Flip-Flops

              The 8-bit register of Figure 20.28 illustrates the operation of a parallel
        register using D flip-flops. A control signal, labeled load, controls writing into
        the register from signal lines, D11 through D18. These lines might be the output
        of multiplexers, so that data from a variety of sources can be loaded into the
        register.

                                                                   Data lines

           D18            D17              D16               D15             D14               D13            D12               D11




                 D   Q          D     Q          D   Q             D    Q           D   Q            D   Q             D   Q          D    Q

                 Clk                Clk           Clk                Clk              Clk             Clk              Clk            Clk



Clock
Load
                         D08              D07            D06                D05             D04              D03               D02             D01


                                                                                Output lines

Figure 20.28 8-Bit Parallel Register
```


## PDF page 800

```text
         Serial In      D     Q      D     Q      D     Q      D     Q       D     Q     Serial Out

                            Clk          Clk          Clk          Clk           Clk




           Clock

         Figure 20.29 5-Bit Shift Register


        SHIFT REGISTER A shift register accepts and/or transfers information serially. Con-
        sider, for example, Figure 20.29, which shows a 5-bit shift register constructed from
        clocked D flip-flops. Data are input only to the leftmost flip-flop.With each clock pulse,
        data are shifted to the right one position, and the rightmost bit is transferred out.
              Shift registers can be used to interface to serial I/O devices. In addition, they can
        be used within the ALU to perform logical shift and rotate functions. In this latter ca-
        pacity, they need to be equipped with parallel read/write circuitry as well as serial.

        Counters
        Another useful category of sequential circuit is the counter. A counter is a register
        whose value is easily incremented by 1 modulo the capacity of the register; that is,
        after the maximum value is achieved the next increment sets the counter value to 0.
        Thus, a register made up of n flip-flops can count up to 2n - 1. An example of a
        counter in the CPU is the program counter.
              Counters can be designated as asynchronous or synchronous, depending on
        the way in which they operate. Asynchronous counters are relatively slow because
        the output of one flip-flop triggers a change in the status of the next flip-flop. In a
        synchronous counter, all of the flip-flops change state at the same time. Because the
        latter type is much faster, it is the kind used in CPUs. However, it is useful to begin
        the discussion with a description of an asynchronous counter.
        RIPPLE COUNTER An asynchronous counter is also referred to as a ripple counter,
        because the change that occurs to increment the counter starts at one end and “rip-
        ples” through to the other end. Figure 20.30 shows an implementation of a 4-bit
        counter using J–K flip-flops, together with a timing diagram that illustrates its be-
        havior. The timing diagram is idealized in that it does not show the propagation
        delay that occurs as the signals move down the series of flip-flops. The output of the
        leftmost flip-flop (Q0) is the least significant bit. The design could clearly be extended
        to an arbitrary number of bits by cascading more flip-flops.
              In the illustrated implementation, the counter is incremented with each clock
        pulse. The J and K inputs to each flip-flop are held at a constant 1. This means that,
        when there is a clock pulse, the output at Q will be inverted (1 to 0; 0 to 1). Note that
        the change in state is shown as occurring with the falling edge of the clock pulse; this
        is known as an edge-triggered flip-flop. Using flip-flops that respond to the transi-
        tion in a clock pulse rather than the pulse itself provides better timing control in
        complex circuits. If one looks at patterns of output for this counter, it can be seen
        that it cycles through 0000, 0001, . . ., 1110, 1111, 0000, and so on.
```


## PDF page 801

```text
 High


                J        Q            J        Q                   J        Q        J        Q


 Clock              Ck                    Ck                           Ck                Ck


                K        Q            K        Q                   K        Q        K        Q
                             Q0                     Q1                          Q2                Q3

                                          (a) Sequential circuit

 Clock

 Q0


 Q1


 Q2


 Q3
                                          (b) Timing diagram

 Figure 20.30 Ripple Counter

SYNCHRONOUS COUNTERS The ripple counter has the disadvantage of the delay
involved in changing value, which is proportional to the length of the counter. To
overcome this disadvantage, CPUs make use of synchronous counters, in which all
of the flip-flops of the counter change at the same time. In this subsection, we pre-
sent a design for a 3-bit synchronous counter. In doing so, we illustrate some basic
concepts in the design of a synchronous circuit.
       For a 3-bit counter, three flip-flops will be needed. Let us use J–K flip-flops.
Label the uncomplemented output of the three flip-flops A, B, C respectively, with C
representing the least significant bit. The first step is to construct a truth table that
relates the J–K inputs and outputs, to allow us to design the overall circuit. Such a
truth table is shown in Figure 20.31a. The first three columns show the possible com-
binations of outputs A, B, and C. They are listed in the order that they will appear as
the counter is incremented. Each row lists the current value of A, B, C and the inputs
to the three flip-flops that will be required to reach the next value of A, B, C.
       To understand the way in which the truth table of Figure 20.31a is constructed,
it may be helpful to recast the characteristic table for the J–K flip-flop. Recall that
this table was presented as follows:

                                  J            K         Qn  1
                                  0            0          Qn
                                  0            1          0
                                  1            0          1
                                  1            1         Qn + 1
```


## PDF page 802

```text
                                                                  C B A Jc Kc Jb Kb Ja Ka
                                                                  0   0   0 0 d 0     d 1        d
                                                                  0   0   1 0 d 1     d d        1
                                                                  0   1   0 0 d d     0 1        d
                                                                  0   1   1 1 d d     1 d        1
                                           (a) Truth table
                                                                  1   0   0 d 0 0     d 1        d
                                                                  1   0   1 d 0 1     d d        1
                                                                  1   1   0 d 0 d     0 1        d
                                                                  1   1   1 d 1 d     1 d        1
                                                BA                                                      BA
         (b) Karnaugh maps            00      01 11          10                              00       01 11           10
                                  0                 1                                    0   d        d       d       d
                  Jc  BA    C                                            Kc  BA C
                                  1   d         d    d       d                           1                    1



                                                BA                                                      BA
                                      00      01 11          10                              00       01 11           10

                                  0             1    d       d                           0   d        d       1
                  Jb  A     C                                            Kb  A    C
                                  1             1    d       d                           1   d        d       1


                                                BA                                                      BA
                                      00      01 11          10                              00       01 11           10

                                  0   1         d    d       1                           0   d        1       1       d
                  Ja  1     C                                            Ka  1    C
                                  1   1         d    d       1                           1   d        1       1       d


         (c) Logic diagram


             1               Ja       A                  Jb       B                           Jc          C       C     B A
                                                                                                                      binary
                                                                                                                      output
                             Ck                          Ck                                      Ck



                             Ka       A                  Kb       B                          Kc           C

          Clock
         Figure 20.31 Design of a Synchronous Counter

        In this form, the table shows the effect that the J and K inputs have on the output.
        Now consider the following organization of the same information:
                                           Qn                 J           K        Qn + 1
                                            0                 0           d          0
                                            0                 1           d          1
                                            1                 d           1          0
                                            1                 d           0          1
```


## PDF page 803

```text
   In this form, the table provides the value of the next output when the inputs and the
   present output are known. This is exactly the information needed to design the
   counter or, indeed, any sequential circuit. In this form, the table is referred to as an
   excitation table.
          Let us return to Figure 20.31a. Consider the first row. We want the value of A
   to remain 0, the value of B to remain 0, and the value of C to go from 0 to 1 with
   the next application of a clock pulse. The excitation table shows that to maintain
   an output of 0, we must have inputs of J = 0 and don’t care for K. To effect a tran-
   sition from 0 to 1, the inputs must be J = 1 and K = d. These values are shown in
   the first row of the table. By similar reasoning, the remainder of the table can be
   filled in.
          Having constructed the truth table of Figure 20.31a, we see that the table
   shows the required values of all of the J and K inputs as functions of the current
   values of A, B, and C. With the aid of Karnaugh maps, we can develop Boolean ex-
   pressions for these six functions. This is shown in part b of the figure. For example,
   the Karnaugh map for the variable Ja (the J input to the flip-flop that produces the
   A output) yields the expression Ja = BC. When all six expressions are derived,
   it is a straightforward matter to design the actual circuit, as shown in part c of
   the figure.



20.5 PROGRAMMABLE LOGIC DEVICES

   Thus far, we have treated individual gates as building blocks, from which arbitrary
   functions can be realized. The designer could pursue a strategy of minimizing the
   number of gates to be used by manipulating the corresponding Boolean expressions.
          As the level of integration provided by integrated circuits increases, other con-
   siderations apply. Early integrated circuits, using small-scale integration (SSI), pro-
   vided from one to ten gates on a chip. Each gate is treated independently, in the
   building-block approach described so far. Figure 20.32 is an example of some SSI
   chips. To construct a logic function, a number of these chips are laid out on a printed
   circuit board and the appropriate pin interconnections are made.
          Increasing levels of integration made it possible to put more gates on a chip
   and to make gate interconnections on the chip as well. This yields the advantages of
   decreased cost, decreased size, and increased speed (because on-chip delays are of
   shorter duration than off-chip delays). A design problem arises, however. For each
   particular logic function or set of functions, the layout of gates and interconnections
   on the chip must be designed. The cost and time involved in such custom chip design
   is high. Thus, it becomes attractive to develop a general-purpose chip that can be
   readily adapted to specific purposes. This is the intent of the programmable logic
   device (PLD).
          There are a number of different types of PLDs in commercial use. Table 20.11
   lists some of the key terms and defines some of the most important types. In this sec-
   tion, we first look at one of the simplest such devices, the programmable logic array
   (PLA) and then introduce perhaps the most important and widely used type of
   PLD, the field-programmable gate array (FPGA).
```


## PDF page 804

```text
                          7400                                              7404
          VCC   4B   4A    4Y 3B    3A   3Y                 VCC   6A   6Y    5A 5Y    4A   4Y
          14    13   12   11   10   9    8                  14    13   12   11   10   9    8




            1    2    3    4    5   6   7                     1    2    3    4    5   6   7
           1A   1B   1Y   2A   2B   2Y GND                   1A   1Y   2A   2Y   3A   3Y GND
                          7408                                              7411
          VCC   4B   4A    4Y 3B    3A   3Y                 VCC   1C   1Y    3C 3B    3A   3Y
          14    13   12   11   10   9    8                  14    13   12   11   10   9    8




            1    2    3    4    5   6   7                     1    2    3    4    5   6   7
           1A   1B   1Y   2A   2B   2Y GND                   1A   1B   2A   2B   2C   2Y GND
                          7422                                              7430
          VCC   2D   2C    NC 2B    2A   2Y                 VCC NC     H     G NC NC       Y
          14    13   12   11   10   9    8                  14 13      12   11   10   9    8




            1    2    3    4    5   6   7                    1    2    3    4    5    6  7
           1A   1B   NC   1C   1D   1Y GND                   A    B    C    D    E    F GND
                          7432                                              7486
          VCC   4B   4A    4Y 3B    3A   3Y                 VCC   4B   4A    4Y 3B    3A   3Y
          14    13   12   11   10   9    8                  14    13   12   11   10   9    8




            1    2    3    4    5   6   7                     1    2    3    4    5   6   7
           1A   1B   1Y   2A   2B   2Y GND                   1A   1B   1Y   2A   2B   2Y GND
        Figure 20.32 Some SSI Chips. Pin layouts from The TTL Data Book for Design Engineers,
        copyright © 1976 Texas Instrument Incorporated.
```


## PDF page 805

```text
Table 20.11 PLD Terminology

 Programmable Logic Device (PLD)
 A general term that refers to any type of integrated circuit used for implementing digital hardware,
 where the chip can be configured by the end user to realize different designs. Programming of such a
 device often involves placing the chip into a special programming unit, but some chips can also be
 configured “in-system.” Also referred to as a field-programmable device (FPD).
 Programmable Logic Array (PLA)
 A relatively small PLD that contains two levels of logic, an AND-plane and an OR-plane, where
 both levels are programmable.

 Programmable Array Logic (PAL)
 A relatively small PLD that has a programmable AND-plane followed by a fixed OR-plane.

 Simple PLD (SPLD)
 A PLA or PAL.

 Complex PLD (CPLD)
 A more complex PLD that consists of an arrangement of multiple SPLD-like blocks on a single
 chip.

 Field-Programmable Gate Array (FPGA)
 A PLD featuring a general structure that allows very high logic capacity. Whereas CPLDs feature
 logic resources with a wide number of inputs (AND planes), FPGAs offer more narrow logic
 resources. FPGAs also offer a higher ratio of flip-flops to logic resources than do CPLDs.

 Logic Block
 A relatively small circuit block that is replicated in an array in an FPD. When a circuit is implemented
 in an FPD, it is first decomposed into smaller sub-circuits that can each be mapped into a logic
 block. The term logic block is mostly used in the context of FPGAs, but it could also refer to a block
 of circuitry in a CPLD.



Programmable Logic Array
The PLA is based on the fact that any Boolean function (truth table) can be ex-
pressed in a sum-of-products (SOP) form, as we have seen. The PLA consists of a
regular arrangement of NOT, AND, and OR gates on a chip. Each chip input is
passed through a NOT gate so that each input and its complement are available to
each AND gate. The output of each AND gate is available to each OR gate, and the
output of each OR gate is a chip output. By making the appropriate connections, ar-
bitrary SOP expressions can be implemented.
      Figure 20.33a shows a PLA with three inputs, eight gates, and two outputs. On
the left is a programmable AND array. The AND array is programmed by establish-
ing a connection between any PLA input or its negation and any AND gate input by
connecting the corresponding lines at their point of intersection. On the right is a
programmable OR array, which involves connecting AND gate outputs to OR gate
inputs. Most larger PLAs contain several hundred gates, 15 to 25 inputs, and 5 to 15
outputs. The connections from the inputs to the AND gates, and from the AND
gates to the OR gates, are not specified until programming time.
      PLAs are manufactured in two different ways to allow easy programming (mak-
ing of connections). In the first, every possible connection is made through a fuse at
```


## PDF page 806

```text
               I1             I2            I3




                                                                  “OR” array




                           “AND” array



            (a) Layout for 3-input 2-output PLA                 O1             O2

              A              B              C




                                                                                    ABC




                                                                                    AB




                                                                                    AC




            (b) Programmed PLA                               ABC  AB     AB  AC
            Figure 20.33    An Example of a Programmable Logic Array
```


## PDF page 807

```text
every intersection point. The undesired connections can then be later removed by
blowing the fuses. This type of PLA is referred to as a field-programmable logic array.
Alternatively, the proper connections can be made during chip fabrication by using an
appropriate mask supplied for a particular interconnection pattern. In either case, the
PLA provides a flexible, inexpensive way of implementing digital logic functions.
     Figure 20.33b shows a programmed PLA that realizes two Boolean expressions.

Field-Programmable Gate Array
The PLA is an example of a simple PLD (SPLD). The difficulty with increasing ca-
pacity of a strict SPLD architecture is that the structure of the programmable logic-
planes grows too quickly in size as the number of inputs is increased. The only
feasible way to provide large capacity devices based on SPLD architectures is then
to integrate multiple SPLDs onto a single chip and provide interconnect to pro-
grammably connect the SPLD blocks together. Many commercial PLD products
exist on the market today with this basic structure, and are collectively referred to as
Complex PLDs (CPLDs). The most important type of CPLD is the FPGA.
      An FPGA consists of an array of uncommitted circuit elements, called logic
blocks, and interconnect resources. An illustration of a typical FPGA architecture is
shown in Figure 20.34. The key components of an FGPA are;
   • Logic block: The configurable logic blocks are where the computation of the
     user’s circuit takes place.
   • I/O block: The I/O blocks connect I/O pins to the circuitry on the chip.


                                                                            Logic
                                                                            block

       I/O
      block




      Figure 20.34 Structure of an FPGA
```


## PDF page 808

```text
                    A0                                                     2-to-1
                                                                           MUX




                              lookup table
                    A1




                                 161
                                                    D     Q
                    A2

                    A3                               Ck




                  Clock
                  Figure 20.35       A Simple FPGA Logic Block

           • Interconnect: These are signal paths available for establishing connections
             among I/O blocks and logic blocks.
              The logic block can be either a combinational circuit or a sequential circuit. In
        essence, the programming of a logic block is done by downloading the contents of a
        truth table for a logic function. Figure 20.35 Shows an example of a simple logic
        block consisting of a D flip-flop, a 2-to-1 multiplexer, and a 16-bit lookup table. The
        lookup table is a memory consisting of 16 1-bit elements, so that 4 input lines are re-
        quired to select one of the 16 bits. Larger logic blocks have larger lookup tables and
        multiple interconnected lookup tables. The combinational logic realized by the
        lookup table can be output directly or stored in the D flip-flop and output synchro-
        nously. A separate one-bit memory controls the multiplexer to determine whether
        the output comes directly from the lookup table or from the flip-flop.
              By interconnecting numerous logic blocks, very complex logic functions can be
        easily implemented.


 20.6 RECOMMENDED READING AND WEB SITE

        [GREG98] is an easy-to-read introduction to the concepts of this chapter. [STON96] is an
        excellent short introduction. A number of textbooks provide more in-depth treatment; these
        include [MANO04] and [FARH04].
              [BROW96] is a worthwhile tutorial on programmable logic devices. [LEON08] looks at
        recent developments in FPGA devices, platforms, and applications.

         BROW96 Brown, S., and Rose, S. “Architecture of FPGAs and CPLDs: A Tutorial.”
             IEEE Design and Test of Computers, Vol. 13, No. 2, 1996.
         FARH04 Farhat, H. Digital Design and Computer Organization. Boca Ratan: CRC
             Press, 2004.
         GREG98 Gregg, J. Ones and Zeros: Understanding Boolean Algebra, Digital Circuits,
             and the Logic of Sets. New York: Wiley, 1998.
         LEON08 Leong, p.“Recent Trends in FPGA Architectures and Applications.” Proceedings,
             4th IEEE International symposium on Electronic Design, Test, and Applications, 2008.
         MANO04 Mano, M., and Kime, C. Logic and Computer Design Fundamentals. Upper
             Saddle River, NJ: Prentice Hall, 2004.
         STON96 Stonham, T. Digital Logic Techniques. London: Chapman & Hall, 1996.
```


## PDF page 809

```text
          Recommended Web site:
           • Digital Logic: Useful collection of circuit diagrams, with interactive features.



 20.7 KEY TERMS AND PROBLEMS

Key Terms

 adder                             graphical symbol                    programmable logic device
 AND gate                          J–K flip-flop                          (PLD)
 assert                            Karnaugh map                        Quine-McKluskey method
 Boolean algebra                   logic block                         read-only memory (ROM)
 clocked S–R flip-flop             lookup table                        register
 combinational circuit             multiplexer                         ripple counter
 complex PLD (CPLD)                NAND gate                           sequential circuit
 counter                           NOR                                 shift register
 decoder                           OR gate                             simple PLD (SPLD)
 D flip-flop                       parallel register                   sum of products (SOP)
 excitation table                  product of sums (POS)               synchronous counter
 field-programmable gate array     programmable array logic            S–R Latch
     (FPGA)                           (PAL)                            truth table
 flip-flop                         programmable logic array            XOR gate
 gates                                (PLA)



        Problems
         20.1   Construct a truth table for the following Boolean expressions:
                a. ABC + A B C
                b. ABC + AB C + A B C
                c. A(BC + BC)
                d. (A + B)(A + C)(A + B)
         20.2   Simplify the following expressions according to the commutative law:
                a. A # B + B # A + C # D # E + C # D # E + E # C # D
                b. A # B + A # C + B # A
                c. (L # M # N)(A # B)(C # D # E)(M # N # L)
                d. F # (K + R) + S # V + W # X + V # S + X # W + (R + K) # F
         20.3   Apply DeMorgan’s theorem to the following equations:
                a. F = V + A + L
                b. F = A + B + C + D
         20.4   Simplify the following expressions:
                a. A = S # T + V # W + R # S # T
                b. A = T # U # V + X # Y + Y
                c. A = F # (E + F + G)
                d. A = (P # Q + R + S # T)T # S
                e. A = D # D # E
```


## PDF page 810

```text
                                                                                      Z1
                                                                     Z1
                            x1                                       Z2         Z2            Z3
                                                                     Z3
                            x2            Combinational                               Z4
                    BCD                   circuit                    Z4
                    digit   x3
                                                                     Z5
                            x4
                                                                     Z6         Z5           Z6
                                                                     Z7
                                                                                      Z7
                                                           (a)




                                                           (b)
                    Figure 20.36    Seven-Segment LED Display Example

                f. A = Y # (W + X + Y + Z) # Z
                g. A = (B # E + C + F) # C
         20.5   Construct the operation XOR from the basic Boolean operations AND, OR and NOT.
         20.6   Given a NOR gate and NOT gates, draw a logic diagram that will perform the three-
                input AND function.
         20.7   Write the Boolean expression for a four-input NAND gate.
         20.8   A combinational circuit is used to control a seven-segment display of decimal digits,
                as shown in Figure 20.36. The circuit has four inputs, which provide the four-bit code
                used in packed decimal representation (010 = 0000, Á, 910 = 1001). The seven out-
                puts define which segments will be activated to display a given decimal digit. Note
                that some combinations of inputs and outputs are not needed.
                a. Develop a truth table for this circuit.
                b. Express the truth table in SOP form.
                c. Express the truth table in POS form.
                d. Provide a simplified expression.
         20.9   Design an 8-to-1 multiplexer.
        20.10   Add an additional line to Figure 20.15 so that it functions as a demultiplexer.
        20.11   The Gray code is a binary code for integers. It differs from the ordinary binary represen-
                tation in that there is just a single bit change between the representations of any two num-
                bers. This is useful for applications such as counters or analog-to-digital converters where
                a sequence of numbers is generated. Because only one bit changes at a time, there is never
                any ambiguity due to slight timing differences.The first eight elements of the code are

                                      Binary Code                Gray Code
                                           000                      000
                                           001                      001
                                           010                      011
                                           011                      010
                                           100                      110
                                           101                      111
                                           110                      101
                                           111                      100
                Design a circuit that converts from binary to Gray code.
```


## PDF page 811

```text
20.12   Design a 5 * 32 decoder using four 3 * 8 decoders (with enable inputs) and one
        2 * 4 decoder.
20.13   Implement the full adder of Figure 20.20 with just five gates. (Hint: Some of the gates
        are XOR gates.)
20.14   Consider Figure 20.20. Assume that each gate produces a delay of 10 ns. Thus, the sum
        output is valid after 30 ns and the carry output after 0 ns. What is the total add time for
        a 32-bit adder
        a. Implemented without carry lookahead, as in Figure 20.19?
        b. Implemented with carry lookahead and using 8-bit adders, as in Figure 20.21?
20.15   An alternative form of the S–R latch has the same structure as Figure 20.22 but uses
        NAND gates instead of NOR gates.
        a. Redo Table 20.10a and 20.10b for S–R latch implemented with NAND gates.
        b. Complete the following table, similar to Table 20.10c

            t       0        1       2       3       4       5       6       7        8       9
            S       0        1       1       1       1       1       0       1        0       1
           R        1        1       0       1       0       1       1       1        0       0



20.16   Consider the graphic symbol for the S–R flip-flop in Figure 20.27. Add additional
        lines to depict a D flip-flop wired from the S–R flip flop.
20.17   Show the structure of a PLA with three inputs (C, B, A) and four outputs
        (O0, O1, O2, O3), with the outputs defined as follows:
                                         O0 = A BC + AB + ABC
                                         O1 = A BC + ABC
                                         O2 = C
                                         O3 = AB + ABC
20.18   An interesting application of a PLA is conversion from the old, obsolete punched
        cards character codes to ASCII codes. The standard punched cards that were so pop-
        ular with computers in the past had 12 rows and 80 columns where holes could be
        punched. Each column corresponded to one character, so each character had a 12-bit
        code. However, only 96 characters were actually used. Consider an application that
        reads punched cards and converts the character codes to ASCII.
        a. Describe a PLA implementation of this application.
        b. Can this problem be solved with a ROM? Explain.
```


## PDF page 812

```text
This page intentionally left blank
```
