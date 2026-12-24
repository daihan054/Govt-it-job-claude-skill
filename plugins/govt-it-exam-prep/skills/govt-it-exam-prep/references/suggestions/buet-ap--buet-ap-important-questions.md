# BUET Assistant Programmer (Exam Controller Office) — Important Question Set & Solutions

**Prepared by:** Question Setting Board — BUET Assistant Programmer (Controller of Examinations Office)  
**Exam Format:** Direct Written (1 Hour | Core CSE: Coding, SQL, Networking, OS, Architecture, DS & Algo, OOP, Web/Security, DLD, SE)

---

## Table of Contents & Topic Importance

> Importance stars are based on **570+ BUET-conducted (`ET: BUET`) written questions** in this repository and the **BUET Assistant Programmer (21.06.2025)** exam pattern.

| # | Topic | Importance | Questions | Why It Matters |
|---|---|---|---|---|
| 1 | [1. C Programming & Output Tracing](#1-c-programming--output-tracing) | ★★★★★ | 10 | Mandatory coding + pointer/recursion tracing in every BUET AP exam |
| 2 | [2. Database Management Systems (DBMS & SQL)](#2-database-management-systems-dbms--sql) | ★★★★★ | 8 | Exam Controller Office core work (Student/Course/Grade SQL, ERD, Normalization) |
| 3 | [3. Computer Networks & Subnetting](#3-computer-networks--subnetting) | ★★★★★ | 8 | Highest BUET written count (95 questions); Subnetting & Switching appear regularly |
| 4 | [4. Operating Systems & Linux](#4-operating-systems--linux) | ★★★★★ | 6 | Deadlock, CPU Scheduling, Page Replacement, and Linux commands are BUET staples |
| 5 | [5. Data Structures & Algorithms](#5-data-structures--algorithms) | ★★★★ | 8 | Tree traversals, Stack/Queue, Heap, Binary Search, Sorting & Graph complexity |
| 6 | [6. Computer Architecture & Digital Logic Design (DLD)](#6-computer-architecture--digital-logic-design-dld) | ★★★★ | 9 | Memory hierarchy (SRAM/DRAM/Cache/Flash), RISC/CISC, K-Map, Universal Gates |
| 7 | [7. Object-Oriented Programming (OOP)](#7-object-oriented-programming-oop) | ★★★★ | 5 | Polymorphism, Access Specifiers, Abstract Class vs Interface, Inheritance tracing |
| 8 | [8. Web Technology & Network Security](#8-web-technology--network-security) | ★★★ | 8 | Form regex validation, SOP, SQLi, XSS vs CSRF, TLS, Firewall/WAF |
| 9 | [9. Software Engineering](#9-software-engineering) | ★★★ | 5 | Waterfall vs Agile, Testing types, UML diagrams, Coupling & Cohesion |

---

## 1. C Programming & Output Tracing

### 1. Write a C program to check whether a given string is a Palindrome or not (without using `strrev()`).

Answer: A palindrome is a word or string that reads the exact same forward and backward, such as `"madam"` or `"radar"`. To check this without `strrev()`, we compare characters from both ends moving toward the center.

```c
#include <stdio.h>
#include <string.h>

int main() {
    char str[100];
    int left, right, isPalindrome = 1;

    printf("Enter a string: ");
    scanf("%s", str);

    left = 0;
    right = strlen(str) - 1;

    while (left < right) {
        if (str[left] != str[right]) {
            isPalindrome = 0;
            break;
        }
        left++;
        right--;
    }

    if (isPalindrome)
        printf("%s is a Palindrome.\n", str);
    else
        printf("%s is NOT a Palindrome.\n", str);

    return 0;
}
```

Line-by-line walk-through
1. `left = 0` points to the first character, and `right = strlen(str) - 1` points to the last character.
2. Inside the `while (left < right)` loop, we compare `str[left]` and `str[right]`.
3. If any pair does not match, we set `isPalindrome = 0` and `break` out of the loop early.
4. Otherwise, `left` moves right (`left++`) and `right` moves left (`right--`) until they meet.

Example
- Input: `madam` -> `m==m`, `a==a` -> Output: `madam is a Palindrome.`
- Input: `hello` -> `h!=o` -> Output: `hello is NOT a Palindrome.`

Points to note
- Time complexity is $O(n)$ and extra space is $O(1)$.
- `scanf("%s", str)` reads a single word without spaces; use `fgets()` if sentences with spaces are expected.

### 2. Write a C function that takes an integer array and its size, and determines whether the array is sorted in ascending order, descending order, or unordered.

Answer: We scan the array once with two boolean flags (`asc = 1` and `desc = 1`). Whenever an adjacent pair breaks ascending or descending order, we turn off that flag.

```c
#include <stdio.h>

void checkOrder(int arr[], int n) {
    int asc = 1, desc = 1;

    for (int i = 0; i < n - 1; i++) {
        if (arr[i] > arr[i + 1])
            asc = 0;
        if (arr[i] < arr[i + 1])
            desc = 0;
    }

    if (asc)
        printf("Ascending order\n");
    else if (desc)
        printf("Descending order\n");
    else
        printf("Unordered\n");
}

int main() {
    int a[] = {2, 5, 8, 12};
    checkOrder(a, 4);
    return 0;
}
```

Line-by-line walk-through
1. Assume the array is both ascending (`asc = 1`) and descending (`desc = 1`) at the start.
2. Loop from `i = 0` to `n - 2` so `arr[i + 1]` stays inside the array bounds.
3. If any element is greater than the next (`arr[i] > arr[i + 1]`), it cannot be ascending (`asc = 0`).
4. If any element is smaller than the next (`arr[i] < arr[i + 1]`), it cannot be descending (`desc = 0`).

Example
- `{2, 5, 8, 12}` -> `asc = 1, desc = 0` -> `Ascending order`
- `{10, 7, 3, 1}` -> `asc = 0, desc = 1` -> `Descending order`
- `{5, 9, 2, 8}` -> `asc = 0, desc = 0` -> `Unordered`

Points to note
- If all elements are equal (like `{4, 4, 4}`), `asc` remains `1` and it prints `Ascending order`.

### 3. Write a C program to find the second largest element in an unsorted integer array in a single pass ($O(n)$ time) without sorting the array.

Answer: We maintain two variables, `first` (largest) and `second` (second largest), initialized to `INT_MIN` from `<limits.h>`, and update them in one loop.

```c
#include <stdio.h>
#include <limits.h>

int main() {
    int arr[] = {12, 35, 1, 10, 34, 1};
    int n = 6;
    int first = INT_MIN, second = INT_MIN;

    for (int i = 0; i < n; i++) {
        if (arr[i] > first) {
            second = first;
            first = arr[i];
        } else if (arr[i] > second && arr[i] != first) {
            second = arr[i];
        }
    }

    if (second == INT_MIN)
        printf("No second largest element exists.\n");
    else
        printf("Second largest = %d\n", second);

    return 0;
}
```

Line-by-line walk-through
1. When `arr[i]` is larger than `first`, the old `first` becomes `second`, and `first` takes `arr[i]`.
2. When `arr[i]` is between `second` and `first` (`arr[i] != first` skips duplicates of the maximum), `second` is updated to `arr[i]`.
3. After one pass, `second` holds the answer in $O(n)$ time and $O(1)$ space.

Example
- Input: `{12, 35, 1, 10, 34, 1}` -> Output: `Second largest = 34`

Points to note
- Using `INT_MIN` handles negative arrays (like `{-5, -2, -10}`) safely, unlike initializing with `0`.

### 4. Write a C program to print all prime numbers between $1$ and $N$, and calculate their sum.

Answer: A prime number is a number greater than $1$ that has no positive divisors other than $1$ and itself. For each number `num` from $2$ to $N$, we test divisibility up to $\sqrt{\text{num}}$.

```c
#include <stdio.h>

int main() {
    int n, sum = 0;
    printf("Enter N: ");
    scanf("%d", &n);

    printf("Primes: ");
    for (int num = 2; num <= n; num++) {
        int isPrime = 1;
        for (int d = 2; d * d <= num; d++) {
            if (num % d == 0) {
                isPrime = 0;
                break;
            }
        }
        if (isPrime) {
            printf("%d ", num);
            sum += num;
        }
    }
    printf("\nSum = %d\n", sum);
    return 0;
}
```

Line-by-line walk-through
1. We start `num` at `2` because `1` is not prime.
2. `d * d <= num` checks divisors only up to $\sqrt{\text{num}}$, making the inner loop fast without needing `<math.h>`.
3. If `num % d == 0`, `num` is composite, so we mark `isPrime = 0` and `break`.
4. If `isPrime` stays `1`, we print `num` and add it to `sum`.

Example
- Input: `N = 10` -> Output: `Primes: 2 3 5 7` and `Sum = 17`

### 5. Write a C program to compute the sum of the series: $1 + 2 + 4 + 7 + 11 + \dots$ up to $N$ terms.

Answer: In this series, the difference between consecutive terms increases by $1$ each time ($+1, +2, +3, +4, \dots$). Starting from `term = 1`, the $i$-th step adds `i` to get the next term.

```c
#include <stdio.h>

int main() {
    int n, term = 1, sum = 0;
    printf("Enter number of terms N: ");
    scanf("%d", &n);

    for (int i = 1; i <= n; i++) {
        sum += term;
        term += i;
    }

    printf("Sum of %d terms = %d\n", n, sum);
    return 0;
}
```

Line-by-line walk-through
1. At `i = 1`: `sum` adds `1`, then `term` becomes `1 + 1 = 2`.
2. At `i = 2`: `sum` adds `2`, then `term` becomes `2 + 2 = 4`.
3. At `i = 3`: `sum` adds `4`, then `term` becomes `4 + 3 = 7`.

Example
- Input: `N = 5` -> Terms are `1, 2, 4, 7, 11` -> Output: `Sum of 5 terms = 25`

### 6. Write a C program using recursion to reverse a string or compute the $N$-th Fibonacci number. Explain the base case and recursive step.

Answer: Recursion is a technique where a function calls itself on a smaller subproblem until it hits a stopping condition called the **base case**. Below is the recursive C program for both tasks.

```c
#include <stdio.h>
#include <string.h>

void reverseStr(char s[], int left, int right) {
    if (left >= right) return;          // Base case
    char temp = s[left];
    s[left] = s[right];
    s[right] = temp;
    reverseStr(s, left + 1, right - 1); // Recursive step
}

int fib(int n) {
    if (n <= 1) return n;               // Base case
    return fib(n - 1) + fib(n - 2);     // Recursive step
}

int main() {
    char word[] = "BUET";
    reverseStr(word, 0, strlen(word) - 1);
    printf("Reversed: %s\n", word);
    printf("6th Fibonacci: %d\n", fib(6));
    return 0;
}
```

Explanation
- **Base case:** Stops the recursion so it does not run forever. In `reverseStr`, it stops when `left >= right`. In `fib`, `fib(0) = 0` and `fib(1) = 1`.
- **Recursive step:** Shrinks the problem toward the base case (`left + 1, right - 1` for string reversal; `fib(n - 1) + fib(n - 2)` for Fibonacci).

Example
- Output: `Reversed: TEUB` and `6th Fibonacci: 8` (sequence: `0, 1, 1, 2, 3, 5, 8`).

### 7. Write a C program to multiply two $3 \times 3$ matrices.

Answer: To multiply two $3 \times 3$ matrices `A` and `B`, each cell `C[i][j]` of the result matrix is the dot product of row `i` of `A` and column `j` of `B`.

```c
#include <stdio.h>

int main() {
    int A[3][3] = {{1, 2, 3}, {4, 5, 6}, {7, 8, 9}};
    int B[3][3] = {{9, 8, 7}, {6, 5, 4}, {3, 2, 1}};
    int C[3][3] = {0};

    for (int i = 0; i < 3; i++) {
        for (int j = 0; j < 3; j++) {
            for (int k = 0; k < 3; k++) {
                C[i][j] += A[i][k] * B[k][j];
            }
        }
    }

    printf("Resultant Matrix:\n");
    for (int i = 0; i < 3; i++) {
        for (int j = 0; j < 3; j++)
            printf("%d ", C[i][j]);
        printf("\n");
    }
    return 0;
}
```

Points to note
- `C[3][3] = {0}` initializes all cells to `0` before accumulating `+=`.
- Matrix multiplication of size $N \times N$ takes $O(N^3)$ time due to the three nested loops.

### 8. Output Tracing (Pointers & Arrays): What will be the output of the following C code?

```c
#include <stdio.h>
int main() {
    int arr[] = {10, 20, 30, 40, 50};
    int *p = arr;
    printf("%d ", *p++);
    printf("%d ", *++p);
    printf("%d\n", ++*p);
    return 0;
}
```

Answer: The output is `10 30 31`.

Step-by-step trace
1. Initially, `p` points to `arr[0]` (`10`).
2. `*p++` is parsed as `*(p++)` because postfix `++` has higher precedence than `*`. It reads `*p` (`10`) first, prints `10`, and then moves `p` to `arr[1]` (`20`).
3. `*++p` is parsed as `*(++p)` because prefix `++` and `*` have equal precedence and evaluate right-to-left. It moves `p` to `arr[2]` (`30`) first, and then prints `30`.
4. `++*p` is parsed as `++(*p)`. It increments the value at `arr[2]` from `30` to `31` (pointer `p` does not move), and prints `31`.

### 9. Output Tracing (Recursion): Find the exact output of the following C function when called as `fun(4)`:

```c
void fun(int n) {
    if (n <= 0) return;
    fun(n - 1);
    printf("%d ", n);
    fun(n - 2);
}
```

Answer: The output is `1 2 3 1 4 1 2`.

Step-by-step trace
- `fun(1)` -> `fun(0)` (returns), prints `1`, `fun(-1)` (returns) -> prints `1`
- `fun(2)` -> `fun(1)` (`1`), prints `2`, `fun(0)` (returns) -> prints `1 2`
- `fun(3)` -> `fun(2)` (`1 2`), prints `3`, `fun(1)` (`1`) -> prints `1 2 3 1`
- `fun(4)` -> `fun(3)` (`1 2 3 1`), prints `4`, `fun(2)` (`1 2`) -> prints `1 2 3 1 4 1 2`

### 10. Output Tracing (Loop & Static Variable): What will the following program print?

```c
#include <stdio.h>
int counter() {
    static int count = 1;
    return count++;
}
int main() {
    for (int i = 0; i < 4; i++)
        printf("%d ", counter());
    return 0;
}
```

Answer: The output is `1 2 3 4`.

Explanation
- A `static` local variable is initialized **only once** and keeps its value between function calls.
- Because `count++` is post-increment, `counter()` returns the current value of `count` first, and then increases `count` by `1` for the next call.
- Across 4 loop iterations, it returns `1`, `2`, `3`, and `4`.

---

## 2. Database Management Systems (DBMS & SQL)

### 1. Consider the Exam Controller Office schema: `Students (student_id, name, dept, batch)`, `Courses (course_id, course_title, credit)`, `Results (student_id, course_id, semester, grade, gpa)`. Write SQL queries for (a)–(d).

Answer: Below are the exact SQL queries for all four parts.

(a) Retrieve all student names, their course titles, and obtained grades for semester `'2025-1'`:
```sql
SELECT s.name, c.course_title, r.grade
FROM Students s
JOIN Results r ON s.student_id = r.student_id
JOIN Courses c ON r.course_id = c.course_id
WHERE r.semester = '2025-1';
```

(b) Retrieve the names of students who obtained grade `'A+'` in more than 2 courses:
```sql
SELECT s.name
FROM Students s
JOIN Results r ON s.student_id = r.student_id
WHERE r.grade = 'A+'
GROUP BY s.student_id, s.name
HAVING COUNT(*) > 2;
```
- `WHERE` filters only `'A+'` rows first, `GROUP BY` groups per student, and `HAVING COUNT(*) > 2` keeps students with more than 2 such courses.

(c) Find the department-wise average GPA, sorted in descending order of average GPA, showing only departments with average GPA $\ge 3.20$:
```sql
SELECT s.dept, AVG(r.gpa) AS avg_gpa
FROM Students s
JOIN Results r ON s.student_id = r.student_id
GROUP BY s.dept
HAVING AVG(r.gpa) >= 3.20
ORDER BY avg_gpa DESC;
```

(d) Find the name of the student(s) with the highest GPA in `'CSE'` department:
```sql
SELECT DISTINCT s.name
FROM Students s
JOIN Results r ON s.student_id = r.student_id
WHERE s.dept = 'CSE'
  AND r.gpa = (
      SELECT MAX(r2.gpa)
      FROM Students s2
      JOIN Results r2 ON s2.student_id = r2.student_id
      WHERE s2.dept = 'CSE'
  );
```
- Using a subquery with `MAX()` returns all tied top students, unlike `LIMIT 1` which only returns one row.

### 2. Given a table `Employee (emp_id, emp_name, dept_id, manager_id, salary, join_date)`, write SQL queries for (a)–(c).

Answer: Below are the SQL queries for each part.

(a) Find duplicate `emp_name` values in the table:
```sql
SELECT emp_name, COUNT(*) AS name_count
FROM Employee
GROUP BY emp_name
HAVING COUNT(*) > 1;
```

(b) Find employees who earn more than their manager (using a Self Join):
```sql
SELECT e.emp_name AS employee, e.salary AS emp_salary, m.salary AS mgr_salary
FROM Employee e
JOIN Employee m ON e.manager_id = m.emp_id
WHERE e.salary > m.salary;
```

(c) Find the second highest salary without using `LIMIT`/`TOP`:
```sql
SELECT MAX(salary) AS second_highest_salary
FROM Employee
WHERE salary < (SELECT MAX(salary) FROM Employee);
```
- The inner subquery finds the maximum salary, and the outer query finds the largest salary strictly below it.

### 3. What is Normalization? Given an unnormalized table `ExamSheet(student_id, student_name, dept_name, dept_head, course_id, course_title, marks, grade)`, normalize it step-by-step up to 3NF/BCNF.

Answer: **Normalization** is the step-by-step process of organizing database tables to remove duplicate data and prevent insertion, update, and deletion anomalies.



*Each normal form removes a specific type of dependency, moving from atomic columns in 1NF to strict super-key determinants in BCNF.*

Step-by-step normalization
1. **1NF (First Normal Form):** Every cell must hold a single atomic value, and the composite primary key is `(student_id, course_id)`.
2. **2NF (Second Normal Form — remove partial dependencies):** `student_name`, `dept_name`, `dept_head` depend only on `student_id`, and `course_title` depends only on `course_id`. Split into three tables:
   - `Student (student_id [PK], student_name, dept_name, dept_head)`
   - `Course (course_id [PK], course_title)`
   - `Enrollment (student_id [FK], course_id [FK], marks, grade)` with PK `(student_id, course_id)`
3. **3NF / BCNF (Third Normal Form — remove transitive dependencies):** In `Student`, `dept_head` depends on `dept_name` (a non-key attribute), not directly on `student_id`. Also in `Enrollment`, if `grade` is determined solely by `marks`, keep `GradeScale(marks, grade)` or separate `Department`:
   - `Department (dept_name [PK], dept_head)`
   - `Student (student_id [PK], student_name, dept_name [FK])`
   - `Course (course_id [PK], course_title)`
   - `Enrollment (student_id [FK], course_id [FK], marks, grade)`

Every determinant in these final tables is a candidate key, so the schema satisfies both 3NF and BCNF.

### 4. Explain Primary Key, Candidate Key, Super Key, and Foreign Key with a concrete example from a University Result Management System.

Answer: Keys uniquely identify rows and link tables together in a relational database.

Consider a table `Student (student_id, nid_no, email, name, dept_id)` and `Department (dept_id, dept_name)`:
- **Super Key:** Any set of one or more columns that uniquely identifies a row. Example: `{student_id}`, `{nid_no}`, `{student_id, name}`, or `{email, name}`.
- **Candidate Key:** A minimal super key with no extra unnecessary columns. Example: `{student_id}`, `{nid_no}`, and `{email}` are all candidate keys.
- **Primary Key (PK):** The single candidate key chosen by the database designer to uniquely identify rows (cannot be `NULL` or duplicate). Example: `student_id`.
- **Foreign Key (FK):** A column in one table that points to the Primary Key of another table to enforce referential integrity. Example: `dept_id` in `Student` references `dept_id` in `Department`.

### 5. Design an ER Diagram for an Online Certificate & Transcript Verification System under the BUET Controller of Examinations Office.

Answer: Below is the entity-relationship design showing entities, primary keys (`[PK]`), attributes, and cardinality ratios (`1:1`, `1:M`, `M:N`).

```text
+------------------+         1       M  +------------------------+
|     Student      |------------------->|       Application      |
+------------------+   submits          +------------------------+
| [PK] student_id  |                    | [PK] app_id            |
|      name        |                    |      type (Cert/Trans) |
|      dept        |                    |      apply_date        |
|      batch       |                    |      status            |
+------------------+                    +------------------------+
        | 1                                        | 1
        |                                          | generates
        | M                                        v 1
+------------------+                    +------------------------+
|      Result      |                    |   VerifiedDocument     |
+------------------+                    +------------------------+
| [PK] result_id   |                    | [PK] doc_id            |
|      semester    |                    |      qr_hash_code      |
|      cgpa        |                    |      issue_date        |
+------------------+                    +------------------------+
                                                   ^ 1
                                                   | verifies
                                                   | M
                                        +------------------------+
                                        |   ExamControllerStaff  |
                                        +------------------------+
                                        | [PK] staff_id          |
                                        |      name, role        |
                                        +------------------------+
```

Cardinality summary
- `Student` to `Application`: **1:M** (one student can submit many applications).
- `Application` to `VerifiedDocument`: **1:1** (each approved application generates one unique QR-coded document).
- `ExamControllerStaff` to `VerifiedDocument`: **1:M** (one staff officer verifies many documents).

### 6. What are the ACID properties of a database transaction? Briefly explain how `COMMIT` and `ROLLBACK` ensure Atomicity and Durability.

Answer: **ACID** is a set of four guarantees that keep database transactions reliable even during errors or power failures.



*ACID properties protect database reliability whenever multiple transactions run concurrently or a crash occurs.*

1. **Atomicity ("All or Nothing"):** Every operation in a transaction must succeed, or none of them take effect.
2. **Consistency:** A transaction moves the database from one valid state to another, obeying all constraints (PK, FK, check rules).
3. **Isolation:** Concurrent transactions do not interfere with each other; intermediate changes stay hidden until committed.
4. **Durability:** Once a transaction finishes, its changes survive system crashes or power loss.

Role of `COMMIT` and `ROLLBACK`
- `ROLLBACK` enforces **Atomicity**: if any step fails mid-transaction (for example, debiting a fee succeeds but issuing the receipt fails), `ROLLBACK` undoes all partial changes.
- `COMMIT` enforces **Durability**: it flushes the transaction log to non-volatile disk storage so the saved changes remain permanent even if the server crashes right after.

### 7. Differentiate between `DELETE`, `TRUNCATE`, and `DROP` in SQL.

Answer: `DELETE`, `TRUNCATE`, and `DROP` all remove data, but they work at different levels (rows vs. whole table) and differ in rollback support.

| Feature | `DELETE` | `TRUNCATE` | `DROP` |
|---|---|---|---|
| **Command Type** | DML (Data Manipulation Language) | DDL (Data Definition Language) | DDL (Data Definition Language) |
| **What It Removes** | Specific rows (using `WHERE`) or all rows | All rows at once (no `WHERE` clause) | All rows **and** the entire table structure |
| **Speed** | Slower (logs each deleted row) | Very fast (deallocates data pages) | Very fast |
| **Rollback** | Can be rolled back inside a transaction | Cannot be rolled back in most DBMSs (e.g., MySQL/Oracle) | Cannot be rolled back |
| **Table Structure** | Remains intact | Remains intact (resets `AUTO_INCREMENT`) | Completely removed from database |

### 8. What is Indexing in DBMS? Compare B-Tree vs. B+ Tree indexing and explain when indexing can degrade write performance.

Answer: **Indexing** is a data structure technique (similar to a book's index) that speeds up `SELECT` queries by letting the database locate rows without scanning the entire table.



*Tree-based indexes keep search paths shallow so the database finds matching rows in a few disk reads.*

| Feature | B-Tree | B+ Tree |
|---|---|---|
| **Data Pointers** | Stored in both internal nodes and leaf nodes | Stored **only in leaf nodes**; internal nodes hold keys only |
| **Leaf Linkage** | Leaf nodes are not linked sequentially | Leaf nodes are linked as a **doubly linked list** |
| **Range Queries** | Slower (must jump back up to internal nodes) | Very fast (scan straight across linked leaf nodes) |
| **Fan-out & Height** | Lower fan-out, slightly taller tree | Higher fan-out, flatter tree, fewer disk I/Os |

Why indexing can degrade write performance
- Every `INSERT`, `UPDATE`, or `DELETE` on an indexed column must also update the B+ Tree index (which may trigger node splits or rebalancing).
- Having too many indexes on a write-heavy table slows down writes and consumes extra disk space.

---

## 3. Computer Networks & Subnetting

### 1. Differentiate between Circuit Switching and Packet Switching. Identify which of the two is predominantly used in Internet communication and justify why.

Answer: **Packet Switching** is predominantly used in Internet communication because it shares network bandwidth efficiently across millions of users and routes around link failures.



*Circuit switching reserves a dedicated end-to-end path before data flows, whereas packet switching shares links dynamically.*

| Feature | Circuit Switching | Packet Switching |
|---|---|---|
| **Path Setup** | Dedicated physical path established before data transfer | No dedicated path; data is split into independent packets |
| **Bandwidth Usage** | Reserved even when idle (wasteful for bursty data) | Shared dynamically among all users (statistical multiplexing) |
| **Delay & Order** | Constant delay; data arrives in order | Variable delay; packets may arrive out of order |
| **Fault Tolerance** | Link failure breaks the call | Packets automatically reroute around failed links |
| **Example** | Traditional telephone network (PSTN) | The Internet (IP networks) |

Why the Internet uses Packet Switching
- Web browsing, email, and file transfers send data in short bursts. Reserving a dedicated circuit for every user would waste massive bandwidth.
- Packet switching allows routers to dynamically route packets around congestion or broken cables, making the Internet scalable and resilient.

### 2. Given the IP address `192.168.111.169/28`, determine (i) Subnet Mask, (ii) Network Address, (iii) Broadcast Address, (iv) First and Last Usable Host IP, and (v) Total valid hosts.

Answer: A `/28` prefix means 28 network bits and $32 - 28 = 4$ host bits.

Step-by-step calculation
1. **(i) Subnet Mask:** 28 ones followed by 4 zeros = `11111111.11111111.11111111.11110000` = **`255.255.255.240`**.
2. **Block Size:** $256 - 240 = 16$ in the 4th octet. The subnet boundaries in the 4th octet are multiples of 16: `0, 16, ..., 160, 176, ...`. Since `169` lies between `160` and `175`, this IP belongs to the `160` block.
3. **(ii) Network Address:** **`192.168.111.160`**
4. **(iii) Broadcast Address:** Next subnet (`176`) minus 1 = **`192.168.111.175`**
5. **(iv) Usable Host Range:** First usable = **`192.168.111.161`**, Last usable = **`192.168.111.174`**
6. **(v) Total Valid Hosts:** $2^4 - 2 = 16 - 2 =$ **`14`**

### 3. Given the network `10.10.0.0/16`, divide it into 8 equal subnets. Find the new subnet mask (dotted-decimal and CIDR) and the first and last usable IP addresses of the 3rd subnet.

Answer: To create 8 equal subnets, we borrow $3$ bits from the host portion because $2^3 = 8$.

Step-by-step calculation
1. **New CIDR Prefix:** $16 + 3 =$ **`/19`**
2. **New Dotted-Decimal Mask:** 19 ones = `11111111.11111111.11100000.00000000` = **`255.255.224.0`**
3. **Block Size (in 3rd octet):** $256 - 224 = 32$.
4. **Subnet Ranges:**
   - 1st subnet: `10.10.0.0` – `10.10.31.255`
   - 2nd subnet: `10.10.32.0` – `10.10.63.255`
   - **3rd subnet:** `10.10.64.0` – `10.10.95.255`
5. **3rd Subnet Usable IPs:**
   - First usable IP: **`10.10.64.1`**
   - Last usable IP: **`10.10.95.254`**

### 4. Compare the OSI 7-layer model with the TCP/IP 4-layer model. List the exact PDUs and two key protocols at the Transport and Application layers.

Answer: Both models organize network communication into layers, where OSI is a theoretical reference model and TCP/IP is the practical model used on the Internet.



*In the OSI model, each layer adds its own header during encapsulation at the sender and removes it at the receiver.*



*The practical TCP/IP model combines OSI's top three layers into Application and bottom two into Network Access.*

```text
+-----------------------+      +-----------------------+
|   7. Application      |      |                       |
|   6. Presentation     | ---> |   4. Application      |  PDU: Data / Message
|   5. Session          |      |      (HTTP, DNS)      |
+-----------------------+      +-----------------------+
|   4. Transport        | ---> |   3. Transport        |  PDU: Segment (TCP) / Datagram (UDP)
+-----------------------+      +-----------------------+
|   3. Network          | ---> |   2. Internet         |  PDU: Packet
+-----------------------+      +-----------------------+
|   2. Data Link        |      |   1. Network Access   |  PDU: Frame (L2) / Bits (L1)
|   1. Physical         | ---> |      (Link)           |
+-----------------------+      +-----------------------+
       OSI (7 Layers)                TCP/IP (4 Layers)
```

Key PDUs and Protocols
- **Transport Layer:** PDU is **Segment** (TCP) or **Datagram** (UDP). Key protocols: **TCP**, **UDP**.
- **Application Layer:** PDU is **Data** (or **Message**). Key protocols: **HTTP/HTTPS**, **DNS** (also SMTP, FTP).

### 5. Differentiate between TCP and UDP. Why does DNS primarily use UDP, whereas HTTP/HTTPS uses TCP?

Answer: TCP provides reliable, ordered delivery with connection setup, while UDP provides fast, connectionless delivery without reliability guarantees.



*TCP establishes a reliable session using a three-way handshake before sending data, whereas UDP sends datagrams immediately.*

| Feature | TCP (Transmission Control Protocol) | UDP (User Datagram Protocol) |
|---|---|---|
| **Connection** | Connection-oriented (3-way handshake) | Connectionless (no handshake) |
| **Reliability** | Guaranteed delivery with ACKs & retransmission | Best-effort; lost packets are not resent |
| **Ordering** | Guarantees in-order delivery | No ordering guarantee |
| **Overhead & Speed** | 20-byte header; slower due to ACKs/flow control | 8-byte header; very fast and lightweight |

Why DNS uses UDP and HTTP uses TCP
- **DNS uses UDP** because a DNS lookup is a tiny single request and single response. Skipping the 3-way handshake makes name resolution fast, and if a packet drops, the client simply retries.
- **HTTP/HTTPS uses TCP** because web pages, files, and TLS handshakes require complete, error-free, and in-order data delivery.

### 6. Explain the roles of DNS, DHCP, and NAT in a campus network like BUET.

Answer: DNS, DHCP, and NAT work together to let thousands of campus devices connect and browse the Internet smoothly.

- **DNS (Domain Name System):** Translates human-friendly domain names (like `buet.ac.bd`) into IP addresses (like `103.x.x.x`) so browsers know which server to contact.
- **DHCP (Dynamic Host Configuration Protocol):** Automatically assigns an IP address, subnet mask, default gateway, and DNS server to every student or staff device when it joins the Wi-Fi or LAN, removing manual setup.
- **NAT (Network Address Translation):** Maps many private campus IP addresses (such as `10.x.x.x` or `192.168.x.x`) to one or a few public IP addresses at the gateway router, saving public IPv4 addresses and hiding internal hosts.

### 7. A noiseless channel has a bandwidth of $3000\text{ Hz}$ transmitting a signal with $8$ discrete levels. Calculate the maximum bit rate using Nyquist's theorem. If the SNR is $30\text{ dB}$, find the channel capacity using Shannon's theorem.

Answer: Nyquist's theorem gives the noiseless bit rate ($18\text{ kbps}$), and Shannon's theorem gives the noisy channel capacity ($\approx 29.9\text{ kbps}$).

1. **Nyquist Bit Rate (Noiseless Channel):**
   - Formula: $\text{Bit Rate} = 2 \times B \times \log_2(L)$
   - Given $B = 3000\text{ Hz}$ and $L = 8$:
   - $\text{Bit Rate} = 2 \times 3000 \times \log_2(8) = 6000 \times 3 =$ **`18,000 bps` (18 kbps)**

2. **Shannon Capacity (Noisy Channel):**
   - First convert $\text{SNR}_{\text{dB}} = 30\text{ dB}$ to linear ratio:
     $\text{SNR} = 10^{\text{dB}/10} = 10^{30/10} = 10^3 = 1000$
   - Formula: $C = B \times \log_2(1 + \text{SNR})$
   - $C = 3000 \times \log_2(1 + 1000) = 3000 \times \log_2(1001) \approx 3000 \times 9.967 =$ **`29,901 bps` ($\approx 29.9\text{ kbps}$)**

### 8. Given the dataword `101101` and generator polynomial $G(x) = x^3 + x + 1$, compute the CRC codeword to be transmitted.

Answer: The transmitted CRC codeword is **`101101011`**.

Step-by-step Modulo-2 division
1. **Generator bits:** $G(x) = 1\cdot x^3 + 0\cdot x^2 + 1\cdot x + 1 = \text{`1011`}$ (degree $k = 3$).
2. **Append $k = 3$ zeros** to the dataword `101101`: padded dividend = `101101000`.
3. **Modulo-2 (XOR) division:**
   ```text
           100001
         ---------
   1011 ) 101101000
          1011
          ----
          000001000
               1011
               ----
                011   <-- Remainder (3 bits)
   ```
4. **Form Codeword:** Replace the 3 appended zeros with the remainder `011`:
   Codeword = `101101` + `011` = **`101101011`**.

Points to note
- At the receiver, dividing `101101011` by `1011` yields a remainder of `000`, confirming no transmission error.

---

## 4. Operating Systems & Linux

### 1. What is Deadlock? State the four necessary conditions for Deadlock (Coffman conditions) and explain Deadlock prevention vs. Deadlock avoidance (Banker's Algorithm).

Answer: **Deadlock** is a permanent blocking situation where a group of processes cannot move forward because each process holds a resource and waits for another resource held by a different process in the same group.



*A cycle in the wait-for graph shows a circular wait, meaning none of the involved processes can proceed.*

Four necessary Coffman conditions (all 4 must hold together)
1. **Mutual Exclusion:** At least one resource is non-shareable (only one process can use it at a time).
2. **Hold and Wait:** A process holds at least one resource while waiting to acquire extra resources held by others.
3. **No Preemption:** Resources cannot be forcibly taken away; a process must release them voluntarily.
4. **Circular Wait:** A closed chain of processes exists ($P_1 \to P_2 \to \dots \to P_n \to P_1$) where each waits for a resource held by the next.

Deadlock Prevention vs. Deadlock Avoidance
- **Deadlock Prevention:** Breaks at least one of the 4 Coffman conditions by design (for example, requiring a process to request all resources at once to break *Hold and Wait*, or numbering resources in order to break *Circular Wait*).
- **Deadlock Avoidance (Banker's Algorithm):** Allows the 4 conditions to exist, but checks every resource request before granting it. Using **Banker's Algorithm**, the OS simulates granting the request and only approves it if the system stays in a **safe state** (meaning there is still a safe sequence for all processes to finish).

### 2. Consider the processes $P_1(0,6), P_2(1,4), P_3(2,2), P_4(3,3)$ (Arrival, Burst). Draw the Gantt chart and calculate Average Waiting Time and Average Turnaround Time for (a) Preemptive SJF (SRTF) and (b) Round Robin ($q = 2$).

Answer: Below are the Gantt charts and calculations using $\text{Turnaround Time (TAT)} = \text{Completion} - \text{Arrival}$ and $\text{Waiting Time (WT)} = \text{TAT} - \text{Burst}$.

**(a) Preemptive SJF (SRTF — Shortest Remaining Time First)**

At `t=0`, $P_1$ starts (remaining 6). At `t=1`, $P_2$ arrives (4 < 5) and preempts $P_1$. At `t=2`, $P_3$ arrives (2 < 3) and preempts $P_2$. $P_3$ finishes at `t=4`. Next, $P_2$ (rem 3) and $P_4$ (rem 3) tie, so earlier-arrived $P_2$ runs `4..7`, then $P_4$ runs `7..10`, and $P_1$ finishes `10..15`.

```text
Gantt Chart (SRTF):
| P1 | P2 | P3 |  P2  |  P4  |   P1   |
0    1    2    4      7     10       15
```

| Process | Arrival | Burst | Completion | TAT ($CT - AT$) | WT ($TAT - BT$) |
|---|---|---|---|---|---|
| $P_1$ | 0 | 6 | 15 | $15 - 0 = 15$ | $15 - 6 = 9$ |
| $P_2$ | 1 | 4 | 7 | $7 - 1 = 6$ | $6 - 4 = 2$ |
| $P_3$ | 2 | 2 | 4 | $4 - 2 = 2$ | $2 - 2 = 0$ |
| $P_4$ | 3 | 3 | 10 | $10 - 3 = 7$ | $7 - 3 = 4$ |

- **Average TAT (SRTF):** $(15 + 6 + 2 + 7) / 4 = 30 / 4 =$ **`7.5`**
- **Average WT (SRTF):** $(9 + 2 + 0 + 4) / 4 = 15 / 4 =$ **`3.75`**

**(b) Round Robin ($q = 2$)**

Ready queue progression: `[P1]` $\to$ `P1(0..2)`, $P_2, P_3$ arrive $\to$ `[P2, P3, P1]` $\to$ `P2(2..4)`, $P_4$ arrives $\to$ `[P3, P1, P4, P2]` $\to$ `P3(4..6)` finishes $\to$ `P1(6..8)` $\to$ `P4(8..10)` $\to$ `P2(10..12)` finishes $\to$ `P1(12..14)` finishes $\to$ `P4(14..15)` finishes.

```text
Gantt Chart (RR, q=2):
| P1 | P2 | P3 | P1 | P4 | P2 | P1 | P4 |
0    2    4    6    8   10   12   14   15
```

| Process | Arrival | Burst | Completion | TAT ($CT - AT$) | WT ($TAT - BT$) |
|---|---|---|---|---|---|
| $P_1$ | 0 | 6 | 14 | $14 - 0 = 14$ | $14 - 6 = 8$ |
| $P_2$ | 1 | 4 | 12 | $12 - 1 = 11$ | $11 - 4 = 7$ |
| $P_3$ | 2 | 2 | 6 | $6 - 2 = 4$ | $4 - 2 = 2$ |
| $P_4$ | 3 | 3 | 15 | $15 - 3 = 12$ | $12 - 3 = 9$ |

- **Average TAT (RR):** $(14 + 11 + 4 + 12) / 4 = 41 / 4 =$ **`10.25`**
- **Average WT (RR):** $(8 + 7 + 2 + 9) / 4 = 26 / 4 =$ **`6.5`**

### 3. Given the page reference string `1, 3, 0, 3, 5, 6, 3, 0, 5, 1` with 3 page frames, calculate the total number of page faults using (a) FIFO and (b) LRU.

Answer: **(a) FIFO produces 9 page faults** and **(b) LRU produces 8 page faults**.

**(a) FIFO (First-In, First-Out — replace the oldest loaded page)**
1. `1` -> `[1]` (**Fault**)
2. `3` -> `[1, 3]` (**Fault**)
3. `0` -> `[1, 3, 0]` (**Fault**)
4. `3` -> `[1, 3, 0]` (Hit)
5. `5` -> `[5, 3, 0]` (**Fault**, replaces `1`)
6. `6` -> `[5, 6, 0]` (**Fault**, replaces `3`)
7. `3` -> `[5, 6, 3]` (**Fault**, replaces `0`)
8. `0` -> `[0, 6, 3]` (**Fault**, replaces `5`)
9. `5` -> `[0, 5, 3]` (**Fault**, replaces `6`)
10. `1` -> `[0, 5, 1]` (**Fault**, replaces `3`)
- **Total FIFO Page Faults = `9`**

**(b) LRU (Least Recently Used — replace the page unused for the longest time)**
1. `1` -> `[1]` (**Fault**)
2. `3` -> `[1, 3]` (**Fault**)
3. `0` -> `[1, 3, 0]` (**Fault**)
4. `3` -> `[1, 0, 3]` (Hit — `3` is now most recent)
5. `5` -> `[0, 3, 5]` (**Fault**, replaces `1`)
6. `6` -> `[3, 5, 6]` (**Fault**, replaces `0`)
7. `3` -> `[5, 6, 3]` (Hit — `3` is now most recent)
8. `0` -> `[6, 3, 0]` (**Fault**, replaces `5`)
9. `5` -> `[3, 0, 5]` (**Fault**, replaces `6`)
10. `1` -> `[0, 5, 1]` (**Fault**, replaces `3`)
- **Total LRU Page Faults = `8`**

### 4. What is Thrashing in virtual memory? How does the Working Set model help prevent it?

Answer: **Thrashing** happens when a system spends more time swapping pages between RAM and disk than executing actual instructions, causing CPU utilization to drop sharply.



*Virtual memory maps active pages into RAM frames; when too few frames are available, constant page swapping causes thrashing.*

How it happens
- Too many processes run at once, so each process gets fewer RAM frames than it actively needs.
- Processes keep causing page faults, which makes the OS think the CPU is idle and load even more processes, worsening the problem.

How the Working Set model prevents it
- A process's **working set** is the set of pages it actively uses within a recent time window ($\Delta$).
- The OS tracks the working set size ($WSS_i$) for each process and ensures total demand $\sum WSS_i \le \text{available RAM frames}$. If demand exceeds RAM, the OS temporarily suspends a process so the remaining ones have enough frames and stop thrashing.

### 5. Differentiate between Process and Thread. Why is Multithreading preferred over multi-process architecture in a web/exam-portal server?

Answer: A **process** is an independent running program with its own isolated memory space, while a **thread** is a lightweight execution unit inside a process that shares memory with other threads of the same process.



*Threads inside the same process share code and heap memory, making context switching much faster than switching processes.*

| Feature | Process | Thread |
|---|---|---|
| **Memory Space** | Separate address space (isolated) | Shares code, data, and heap with sibling threads |
| **Creation & Context Switch** | Heavy and slow | Fast and lightweight |
| **Communication** | Needs IPC (pipes, sockets, shared memory) | Direct communication via shared memory |
| **Fault Isolation** | One crash does not crash other processes | One unhandled crash can bring down the process |

Why Multithreading is preferred in servers
- When thousands of students check exam results at the same time, spawning a new process per request consumes too much RAM and CPU time.
- Threads share the same memory and database connection pool, so context switching is fast and the server handles high concurrency smoothly.

### 6. Write single-line Linux/Unix shell commands for tasks (a)–(e).

Answer: Below are the exact single-line Linux commands for each task.

- **(a) Set permissions `rwx` for owner (`7`), `r-x` for group (`5`), and `---` for others (`0`) on `result.sh`:**
  ```bash
  chmod 750 result.sh
  ```
- **(b) Count lines containing `"FAILED"` in `exam_log.txt` (case-insensitive):**
  ```bash
  grep -ic "FAILED" exam_log.txt
  ```
- **(c) Display real-time CPU/memory usage of processes, and free RAM/swap memory:**
  ```bash
  top && free -h
  ```
  *(Note: `top` shows live CPU/memory per process; `free -h` shows free RAM and swap.)*
- **(d) Find all `.sql` files inside `/var/backups` modified in the last 7 days:**
  ```bash
  find /var/backups -type f -name "*.sql" -mtime -7
  ```
- **(e) Kill a stuck process with PID `4521` forcefully (`SIGKILL`):**
  ```bash
  kill -9 4521
  ```

---

## 5. Data Structures & Algorithms

### 1. Differentiate between Stack and Queue. Give two real-world computer science applications of each.

Answer: A **Stack** follows **LIFO** (Last-In, First-Out), while a **Queue** follows **FIFO** (First-In, First-Out).

| Feature | Stack | Queue |
|---|---|---|
| **Order** | LIFO (last item added leaves first) | FIFO (first item added leaves first) |
| **Main Operations** | `push()` (insert) and `pop()` (remove) at one end (`top`) | `enqueue()` at `rear`, `dequeue()` at `front` |
| **Applications** | 1. Function call stack / Recursion<br>2. Undo/Redo & Infix-to-Postfix conversion | 1. OS CPU / Print job scheduling<br>2. Breadth-First Search (BFS) & request buffers |

### 2. Convert the infix expression `(A + B * C) - D / (E ^ F)` into Postfix notation showing the stack state at each step.

Answer: The Postfix expression is **`A B C * + D E F ^ / -`**.

Operator precedence: `^` (highest, right-to-left) > `*`, `/` > `+`, `-` (lowest).

| Step | Symbol | Action | Stack | Postfix Output |
|---|---|---|---|---|
| 1 | `(` | Push `(` | `(` | |
| 2 | `A` | Output `A` | `(` | `A` |
| 3 | `+` | Push `+` | `( +` | `A` |
| 4 | `B` | Output `B` | `( +` | `A B` |
| 5 | `*` | `*` > `+`, push `*` | `( + *` | `A B` |
| 6 | `C` | Output `C` | `( + *` | `A B C` |
| 7 | `)` | Pop until `(` | *(empty)* | `A B C * +` |
| 8 | `-` | Push `-` | `-` | `A B C * +` |
| 9 | `D` | Output `D` | `-` | `A B C * + D` |
| 10 | `/` | `/` > `-`, push `/` | `- /` | `A B C * + D` |
| 11 | `(` | Push `(` | `- / (` | `A B C * + D` |
| 12 | `E` | Output `E` | `- / (` | `A B C * + D E` |
| 13 | `^` | Push `^` | `- / ( ^` | `A B C * + D E` |
| 14 | `F` | Output `F` | `- / ( ^` | `A B C * + D E F` |
| 15 | `)` | Pop until `(` | `- /` | `A B C * + D E F ^` |
| 16 | End | Pop all remaining | *(empty)* | **`A B C * + D E F ^ / -`** |

### 3. Given the Post-order traversal `D E B F G C A` and In-order traversal `D B E A F C G`, reconstruct the binary tree and write its Pre-order traversal.

Answer: The Pre-order traversal is **`A B D E C F G`**.

Reconstruction steps
1. The last element of Post-order (`D E B F G C A`) is the root: **`A`**.
2. In In-order (`D B E | A | F C G`), elements left of `A` (`D B E`) form the left subtree, and elements right of `A` (`F C G`) form the right subtree.
3. For the left subtree (`D B E`, Post-order `D E B`): root is **`B`**, left child is `D`, right child is `E`.
4. For the right subtree (`F C G`, Post-order `F G C`): root is **`C`**, left child is `F`, right child is `G`.

```text
        A
       / \
      B   C
     / \ / \
    D  E F  G
```

- **Pre-order (Root $\to$ Left $\to$ Right):** **`A B D E C F G`**

### 4. Insert the keys `15, 25, 10, 30, 20, 35, 5` sequentially into an initially empty Max-Heap and show the final tree and its array representation.

Answer: In a Max-Heap, every parent is greater than or equal to its children. Each new key is added at the next open spot and "bubbled up" (swapped with its parent) while it is larger than its parent.

Step-by-step array trace
- Insert `15` -> `[15]`
- Insert `25` -> `[15, 25]` -> swap `25` & `15` -> `[25, 15]`
- Insert `10` -> `[25, 15, 10]`
- Insert `30` -> `[25, 15, 10, 30]` -> swap with `15`, then `25` -> `[30, 25, 10, 15]`
- Insert `20` -> `[30, 25, 10, 15, 20]` (since `20 < 25`, no swap)
- Insert `35` -> `[30, 25, 10, 15, 20, 35]` -> swap with `10`, then `30` -> `[35, 25, 30, 15, 20, 10]`
- Insert `5` -> `[35, 25, 30, 15, 20, 10, 5]`

```text
Final Max-Heap Tree:
        35
       /  \
     25    30
    / \    / \
   15 20  10  5
```

- **Final Array Representation (0-indexed):** **`[35, 25, 30, 15, 20, 10, 5]`**

### 5. Write an algorithm/function for Binary Search and derive its worst-case time complexity using Big-O notation.

Answer: **Binary Search** finds a target value in a **sorted** array by repeatedly cutting the search space in half.



*Each comparison eliminates half of the remaining elements, giving $O(\log n)$ worst-case search time.*

```c
int binarySearch(int arr[], int n, int target) {
    int low = 0, high = n - 1;
    while (low <= high) {
        int mid = low + (high - low) / 2;
        if (arr[mid] == target)
            return mid;
        else if (arr[mid] < target)
            low = mid + 1;
        else
            high = mid - 1;
    }
    return -1;
}
```

Worst-case Time Complexity derivation
- At each step, the search interval of size $n$ shrinks by half: $n \to \frac{n}{2} \to \frac{n}{4} \to \dots \to 1$.
- After $k$ comparisons, the remaining size is $\frac{n}{2^k} = 1 \implies 2^k = n \implies k = \log_2 n$.
- Therefore, worst-case time complexity is **$O(\log n)$**.

### 6. Compare Merge Sort and Quick Sort in terms of Time Complexity (Best, Average, Worst), Space Complexity, and Stability.

Answer: Merge Sort guarantees $O(n \log n)$ time and stability using extra memory, while Quick Sort is faster in practice in-place but has an $O(n^2)$ worst case.

| Feature | Merge Sort | Quick Sort |
|---|---|---|
| **Best Time** | $O(n \log n)$ | $O(n \log n)$ |
| **Average Time** | $O(n \log n)$ | $O(n \log n)$ |
| **Worst Time** | $O(n \log n)$ | $O(n^2)$ (bad pivot on sorted data) |
| **Space Complexity** | $O(n)$ (needs temporary array) | $O(\log n)$ (in-place, recursion stack) |
| **Stability** | **Stable** (keeps equal elements' order) | **Unstable** (standard implementation) |

### 7. Compare Adjacency Matrix and Adjacency List representations of a graph. For a sparse graph ($V = 10{,}000$, $E = 20{,}000$), which one is more efficient for BFS/DFS, and why?

Answer: For a sparse graph ($V = 10{,}000$, $E = 20{,}000$), **Adjacency List** is far more memory- and time-efficient for BFS/DFS.

| Feature | Adjacency Matrix | Adjacency List |
|---|---|---|
| **Space Complexity** | $O(V^2)$ | $O(V + E)$ |
| **Edge Lookup `(u, v)`** | $O(1)$ | $O(\text{degree}(u))$ |
| **BFS / DFS Time** | $O(V^2)$ | $O(V + E)$ |

Why Adjacency List wins for $V = 10{,}000, E = 20{,}000$
- **Memory:** An Adjacency Matrix needs $10{,}000 \times 10{,}000 = 10^8$ cells ($\approx 400\text{ MB}$ for 4-byte ints), mostly zeros. An Adjacency List stores only $V + 2E \approx 50{,}000$ entries (under $1\text{ MB}$).
- **BFS/DFS Speed:** A matrix must scan all $V$ columns per vertex ($10^8$ checks), whereas an Adjacency List visits only actual neighbors ($O(V + E) \approx 30{,}000$ steps).

### 8. Explain Dijkstra's shortest path algorithm and why it fails on graphs with negative-weight edges.

Answer: **Dijkstra's Algorithm** finds the shortest path from a single source vertex to all other vertices in a weighted graph with **non-negative** edge weights.

How it works
1. Set `dist[source] = 0` and all other distances to $\infty$.
2. Repeatedly pick the unvisited vertex $u$ with the smallest `dist[u]` (using a Min-Priority Queue) and mark it finalized.
3. For each neighbor $v$ of $u$, relax the edge: if `dist[u] + weight(u, v) < dist[v]`, update `dist[v]`.

Why it fails with negative-weight edges
- Dijkstra is **greedy**: once a vertex $u$ is picked as the minimum, it assumes `dist[u]` is final and never revisits $u$.
- If a negative edge exists later on another path, that path could reach $u$ with a **smaller** total cost after $u$ was already finalized.
- **Alternative:** Use the **Bellman-Ford Algorithm** ($O(VE)$), which handles negative edges and detects negative cycles.

---

## 6. Computer Architecture & Digital Logic Design (DLD)

### 1. Differentiate between SRAM and DRAM. Also write the differences between Cache Memory and Flash Memory.

Answer: SRAM and DRAM are both volatile RAM types used for speed vs. capacity, while Cache and Flash differ in volatility, speed, and system role.

**(a) SRAM vs. DRAM**

| Feature | SRAM (Static RAM) | DRAM (Dynamic RAM) |
|---|---|---|
| **Cell Structure** | 6 transistors (flip-flop) | 1 transistor + 1 capacitor |
| **Refresh Needed?** | No (holds data as long as powered) | Yes (capacitor leaks charge, must refresh constantly) |
| **Speed & Cost** | Very fast, expensive, low density | Slower than SRAM, cheaper, high density |
| **Primary Use** | CPU Cache (L1, L2, L3) | Main System Memory (RAM) |

**(b) Cache Memory vs. Flash Memory**

| Feature | Cache Memory | Flash Memory |
|---|---|---|
| **Volatility** | Volatile (loses data on power off) | Non-volatile (retains data without power) |
| **Technology** | Built with SRAM | Built with floating-gate transistors (NAND/NOR) |
| **Speed** | Nanoseconds (~1–10 ns) | Microseconds to milliseconds (much slower) |
| **Primary Use** | Stores frequently used CPU instructions/data | Permanent storage (SSDs, USB drives, BIOS/ROM) |

### 2. Explain the Memory Hierarchy in terms of speed, cost per bit, and capacity. What is Cache Hit Ratio and Effective Access Time?

Answer: The **Memory Hierarchy** balances speed and cost by placing small, ultra-fast memory near the CPU and large, cheaper storage farther away.



*Moving down the memory hierarchy increases storage capacity while decreasing speed and cost per bit.*

```text
          /\          Registers      (Fastest, Highest Cost/bit, Smallest)
         /  \
        /----\        Cache (L1/L2/L3)
       /------\       Main Memory (DRAM)
      /--------\      Secondary Storage (SSD / HDD)  (Slowest, Lowest Cost/bit, Largest)
```

- As you move **down** the hierarchy: **Speed decreases**, **Cost per bit decreases**, and **Capacity increases**.
- **Cache Hit Ratio ($h$):** The fraction of memory accesses found in the cache: $h = \frac{\text{Cache Hits}}{\text{Total Memory Accesses}}$.
- **Effective Access Time (EAT):** If cache access time is $T_c$, main memory access time is $T_m$, and hit ratio is $h$:
  $\text{EAT} = h \cdot T_c + (1 - h)(T_c + T_m)$ (or $h \cdot T_c + (1 - h) \cdot T_m$ for parallel lookup).

### 3. Differentiate between RISC and CISC architectures with examples.

Answer: RISC uses simple, fixed-length instructions that execute quickly, while CISC uses rich, variable-length instructions that do more work per instruction.



*RISC relies on simple load/store instructions and more registers, whereas CISC embeds complex operations into hardware instructions.*

| Feature | RISC (Reduced Instruction Set Computer) | CISC (Complex Instruction Set Computer) |
|---|---|---|
| **Instruction Set** | Small, simple instructions | Large, complex instructions |
| **Instruction Length** | Fixed length (e.g., 32 bits) | Variable length |
| **Execution Time** | Mostly 1 clock cycle per instruction | Multiple clock cycles per instruction |
| **Memory Access** | Load/Store architecture (only `LOAD`/`STORE` touch RAM) | Instructions can operate directly on memory |
| **Pipelining** | Easy and highly efficient | Harder due to variable instruction sizes |
| **Examples** | ARM, RISC-V, MIPS | Intel x86, AMD64 |

### 4. What is Instruction Pipelining? Briefly explain the three types of pipeline hazards.

Answer: **Instruction Pipelining** is a CPU technique that overlaps the execution stages (Fetch, Decode, Execute, Memory, Write-back) of multiple instructions at the same time—like an assembly line—to increase instruction throughput.

Three types of pipeline hazards (situations that stall the pipeline)
1. **Structural Hazard:** Two instructions need the same hardware unit at the same clock cycle (for example, fetching an instruction and reading data from a single shared memory).
2. **Data Hazard:** An instruction depends on the result of a previous instruction that has not finished yet (for example, `ADD R1, R2, R3` followed immediately by `SUB R4, R1, R5`).
3. **Control (Branch) Hazard:** A branch or jump instruction (`if`, `goto`) changes the program flow, so the CPU does not know which next instruction to fetch until the branch condition resolves.

### 5. Differentiate between a Microprocessor and a Microcontroller. What are the roles of PC, MAR, and IR?

Answer: A microprocessor is a standalone CPU chip needing external RAM/I/O, whereas a microcontroller integrates CPU, memory, and I/O on one chip for embedded control.

| Feature | Microprocessor | Microcontroller |
|---|---|---|
| **Components** | Only CPU (ALU, Control Unit, Registers) | CPU + RAM + ROM/Flash + Timers + I/O ports on one chip |
| **Application** | General-purpose computing (PCs, servers) | Dedicated embedded tasks (washing machines, IoT) |
| **Cost & Power** | Higher cost and higher power | Low cost and low power |

Roles of key CPU registers
- **Program Counter (PC):** Holds the memory address of the **next** instruction to be fetched.
- **Memory Address Register (MAR):** Holds the memory address currently being read from or written to.
- **Instruction Register (IR):** Holds the current instruction that was just fetched from memory while it is decoded.

### 6. Simplify the Boolean function $F(A, B, C, D) = \Sigma m(0, 1, 2, 5, 8, 9, 10)$ using a Karnaugh Map (K-Map) and draw the simplified logic circuit.

Answer: The simplified Boolean expression is **$F = \bar{B}\bar{C} + \bar{B}\bar{D} + \bar{A}\bar{C}D$**.

4-Variable K-Map (rows = $AB$, columns = $CD$ in Gray code)
```text
        CD
   AB \ 00  01  11  10
   00 | 1 | 1 | 0 | 1 |   (m0, m1, m3, m2)
   01 | 0 | 1 | 0 | 0 |   (m4, m5, m7, m6)
   11 | 0 | 0 | 0 | 0 |   (m12, m13, m15, m14)
   10 | 1 | 1 | 0 | 1 |   (m8, m9, m11, m10)
```

Grouping adjacent 1s
1. **Quad 1** `(m0, m1, m8, m9)`: $A$ changes, $D$ changes; $B=0, C=0$ stay constant $\implies \bar{B}\bar{C}$.
2. **Quad 2** `(m0, m2, m8, m10)`: $A$ changes, $C$ changes; $B=0, D=0$ stay constant $\implies \bar{B}\bar{D}$.
3. **Pair 3** `(m1, m5)`: $B$ changes; $A=0, C=0, D=1$ stay constant $\implies \bar{A}\bar{C}D$.

Simplified Logic Circuit (AND-OR)
```text
B' ---|
      | AND )---+
C' ---|         |
                |
B' ---|         |
      | AND )---+---( OR )--- F = B'C' + B'D' + A'C'D
D' ---|         |
                |
A',C',D-| AND )-+
```

### 7. Why are NAND and NOR gates called Universal Gates? Implement a 2-input XOR gate using only 2-input NAND gates (minimum 4 gates).

Answer: **NAND** and **NOR** are called **Universal Gates** because any basic logic gate (`NOT`, `AND`, `OR`) and any Boolean function can be built using only NAND gates or only NOR gates.

2-input XOR using 4 NAND gates ($Y = A \oplus B$)
```text
A --+---(NAND1)---+---(NAND2)---+
    |             |             |
    |   +---------+             +---(NAND4)--- Y = A XOR B
    |   |                       |
B --+---(NAND1)---+---(NAND3)---+
                  |
                  +--- (from NAND1 output to both NAND2 & NAND3)
```

Algebraic proof
1. Output of `NAND1`: $Y_1 = \overline{A \cdot B}$
2. Output of `NAND2`: $Y_2 = \overline{A \cdot Y_1} = \overline{A \cdot \overline{AB}} = A\bar{B}$
3. Output of `NAND3`: $Y_3 = \overline{B \cdot Y_1} = \overline{B \cdot \overline{AB}} = \bar{A}B$
4. Output of `NAND4`: $Y = \overline{Y_2 \cdot Y_3} = \overline{(A\bar{B}) \cdot (\bar{A}B)} = A\bar{B} + \bar{A}B = A \oplus B$

### 8. Differentiate between a Latch and a Flip-Flop. Also distinguish between Combinational and Sequential circuits with examples.

Answer: A Latch is level-triggered (responds while an enable signal is active), while a Flip-Flop is edge-triggered (changes state only on a clock edge).

**(a) Latch vs. Flip-Flop**

| Feature | Latch | Flip-Flop |
|---|---|---|
| **Triggering** | Level-triggered (active HIGH or LOW) | Edge-triggered (rising or falling clock edge) |
| **Clock Input** | No clock (uses Enable signal) | Uses a Clock (`CLK`) signal |
| **Use Case** | Simple buffers, asynchronous storage | Registers, counters, synchronous circuits |

**(b) Combinational vs. Sequential Circuits**

| Feature | Combinational Circuit | Sequential Circuit |
|---|---|---|
| **Output Depends On** | Present inputs only | Present inputs **and** past state (memory) |
| **Memory / Clock** | No memory, no clock | Contains memory elements (flip-flops) and clock |
| **Examples** | Adder, Multiplexer (MUX), Decoder | Counter, Shift Register, Flip-Flop |

### 9. Convert `(110101.101)_2` to Octal and Hexadecimal, and perform `25 - 39` using 8-bit 2's complement binary arithmetic.

Answer: `(110101.101)_2` = **`(65.5)_8`** = **`(35.A)_16`**, and `25 - 39` = **`11110010`** (`-14`).

1. **Binary to Octal (group 3 bits from the binary point):**
   - `110 101 . 101` -> `6 5 . 5` = **`(65.5)_8`**

2. **Binary to Hexadecimal (group 4 bits from the binary point, pad zeros):**
   - `0011 0101 . 1010` -> `3 5 . A` = **`(35.A)_16`**

3. **8-bit 2's Complement Subtraction (`25 - 39 = 25 + (-39)`):**
   - $+25$ in 8-bit binary = `00011001`
   - $+39$ in 8-bit binary = `00100111`
   - 1's complement of $39$ = `11011000`
   - Add $1$ to get $-39$ (2's complement) = `11011001`
   - Add `25 + (-39)`:
     ```text
       00011001   (+25)
     + 11011001   (-39)
     ----------
       11110010   (-14, MSB is 1 -> negative)
     ```
   - Check magnitude: 2's complement of `11110010` = `00001101 + 1` = `00001110` = `14`, so result is **`-14`**.

---

## 7. Object-Oriented Programming (OOP)

### 1. What is Polymorphism in OOP? Explain Compile-time Polymorphism (Method Overloading) and Runtime Polymorphism (Method Overriding) with C++ or Java code examples.

Answer: **Polymorphism** ("many forms") allows a single function name or parent reference to behave differently depending on the inputs or the actual object type.



*Compile-time polymorphism resolves calls using parameter signatures, while runtime polymorphism resolves overridden methods using the actual object type.*

1. **Compile-time Polymorphism (Method Overloading):** Multiple methods in the same class share the same name but have **different parameter lists** (number or types of parameters). The compiler decides which one to call at compile time.
2. **Runtime Polymorphism (Method Overriding):** A child class provides its own version of a method already defined in the parent class with the **exact same signature**. The JVM (or C++ `virtual` table) decides which version to run at runtime based on the actual object.

```java
class Calculator {
    // Compile-time polymorphism: Method Overloading
    int add(int a, int b) { return a + b; }
    double add(double a, double b) { return a + b; }
}

class Shape {
    void draw() { System.out.println("Drawing Shape"); }
}

class Circle extends Shape {
    // Runtime polymorphism: Method Overriding
    @Override
    void draw() { System.out.println("Drawing Circle"); }
}

public class Main {
    public static void main(String[] args) {
        Calculator c = new Calculator();
        System.out.println(c.add(2, 3));       // Calls int add
        System.out.println(c.add(2.5, 3.5));   // Calls double add

        Shape s = new Circle();                // Parent reference, Child object
        s.draw();                              // Output: Drawing Circle
    }
}
```

Points to note
- In C++, runtime polymorphism requires the `virtual` keyword on the parent method; in Java, non-static, non-private methods are virtual by default.

### 2. Differentiate between `public`, `private`, and `protected` access specifiers in C++/Java.

Answer: Access specifiers control where a class's variables and methods can be seen or modified, which protects internal data from accidental misuse.

| Access Specifier | Same Class | Subclass (Child Class) | Other Classes / Outside World |
|---|---|---|---|
| `public` | Yes | Yes | Yes |
| `protected` | Yes | Yes | No (except same package in Java / `friend` in C++) |
| `private` | Yes | No | No |

Points to note
- In C++, class members are `private` by default; in Java, members without a keyword are *package-private* (default).

### 3. Compare Abstract Class vs. Interface in Java/OOP. When should you use an interface instead of an abstract class?

Answer: Both achieve abstraction, but an **abstract class** shares common state and code across closely related classes ("IS-A"), while an **interface** defines a pure capability contract ("CAN-DO") that unrelated classes can implement.

| Feature | Abstract Class | Interface |
|---|---|---|
| **Inheritance** | Single inheritance (`extends` only 1 class) | Multiple inheritance (`implements` many interfaces) |
| **Methods** | Can have both abstract and concrete methods | Mainly abstract methods (`default`/`static` allowed in modern Java) |
| **Variables** | Can have instance variables (mutable state) | Only `public static final` constants |
| **Constructors** | Can have constructors | Cannot have constructors |

When to use an Interface
- When you need **multiple inheritance** of behavior (e.g., `ExamPortal` implements `Printable`, `Exportable`).
- When unrelated classes share a common capability (e.g., `Student` and `Course` both implement `Searchable`).

### 4. What is Encapsulation and Abstraction? How do getters/setters and access modifiers enforce encapsulation?

Answer: **Encapsulation** bundles data and methods inside a single class and hides internal fields from direct external access. **Abstraction** hides complex implementation details and shows only the essential features to the user.

How getters/setters and access modifiers enforce encapsulation
- Fields (such as `private double cgpa;`) are marked `private` so external code cannot assign invalid values like `student.cgpa = -5.0;`.
- Controlled access is given through `public` getter and setter methods, where validation logic inside `setCgpa(double val)` rejects out-of-range values (`val < 0.0 || val > 4.0`).

### 5. Output Tracing (OOP): Predict the output of the following C++/Java inheritance snippet involving constructor chaining and overridden methods.

```java
class Parent {
    Parent() { System.out.print("P-Init "); }
    void show() { System.out.print("P-Show "); }
}
class Child extends Parent {
    Child() { System.out.print("C-Init "); }
    @Override
    void show() { System.out.print("C-Show "); }
}
public class Test {
    public static void main(String[] args) {
        Parent obj = new Child();
        obj.show();
    }
}
```

Answer: The output is `P-Init C-Init C-Show`.

Step-by-step trace
1. `new Child()` first automatically calls the `Parent()` constructor before running the `Child()` constructor body (`P-Init `, then `C-Init `).
2. `obj` has reference type `Parent` but points to a `Child` object. Because `show()` is overridden, runtime polymorphism calls `Child.show()` (`C-Show `).

---

## 8. Web Technology & Network Security

### 1. Write HTML and JavaScript code to create a student registration form with a Student ID field (format: 2 digits, 2 uppercase letters, 3 digits, e.g., `21CS045`) and validate it on submit without reloading the page.

Answer: We use `event.preventDefault()` to stop the form from reloading the page and a regular expression `^[0-9]{2}[A-Z]{2}[0-9]{3}$` to validate the exact Student ID format.

```html
<!DOCTYPE html>
<html>
<body>
  <form id="regForm">
    <label for="studentId">Student ID:</label>
    <input type="text" id="studentId" placeholder="e.g. 21CS045" required />
    <button type="submit">Register</button>
    <p id="msg"></p>
  </form>

  <script>
    document.getElementById("regForm").addEventListener("submit", function (e) {
      e.preventDefault(); // Prevents page reload
      const id = document.getElementById("studentId").value.trim();
      const pattern = /^[0-9]{2}[A-Z]{2}[0-9]{3}$/;
      const msg = document.getElementById("msg");

      if (pattern.test(id)) {
        msg.textContent = "Valid Student ID: " + id;
        msg.style.color = "green";
      } else {
        msg.textContent = "Invalid ID! Use format like 21CS045.";
        msg.style.color = "red";
      }
    });
  </script>
</body>
</html>
```

Points to note
- `^` and `$` anchor the regex so extra characters before or after `21CS045` are rejected.

### 2. Differentiate between HTTP and HTTPS. Explain how TLS/SSL ensures both Confidentiality and Integrity.

Answer: **HTTP** sends web data in plain text over port `80`, while **HTTPS** wraps HTTP inside **TLS/SSL** encryption over port `443` so eavesdroppers cannot read or alter the data.



*During the TLS handshake, the client and server authenticate via certificates and agree on a shared symmetric key for encrypted communication.*

| Feature | HTTP | HTTPS |
|---|---|---|
| **Security** | Plain text (no encryption) | Encrypted via TLS/SSL |
| **Default Port** | Port `80` | Port `443` |
| **Certificate** | Not required | Requires a Digital Certificate (CA-signed) |
| **Use Case** | Static public pages | Logins, banking, exam result portals |

How TLS ensures Confidentiality and Integrity
- **Confidentiality:** After the handshake, TLS encrypts every packet with a shared symmetric session key (like AES), so anyone intercepting traffic sees only unreadable ciphertext.
- **Integrity:** TLS attaches a Message Authentication Code (**MAC** / AEAD tag) to each record. If an attacker changes even 1 bit in transit, the MAC check fails and the packet is rejected.

### 3. Differentiate between HTTP Session and HTTP Cookies, and between `GET` and `POST` requests.

Answer: Cookies store small data on the **client browser**, whereas Sessions store user state on the **server**. `GET` requests fetch data via URL parameters, while `POST` requests send data in the request body.

**(a) HTTP Session vs. HTTP Cookies**

| Feature | HTTP Cookie | HTTP Session |
|---|---|---|
| **Where Stored** | Client's browser | Web server (memory/DB/Redis) |
| **Security** | Lower (user can view/edit unless `HttpOnly`) | Higher (only a Session ID is sent in a cookie) |
| **Lifetime & Size** | Can persist for days/months; ~4 KB limit | Ends on logout/timeout; stores larger objects |

**(b) `GET` vs. `POST`**

| Feature | `GET` | `POST` |
|---|---|---|
| **Data Location** | Appended in URL query string (`?id=101`) | Sent inside HTTP request body |
| **Purpose** | Retrieve data (idempotent, cacheable) | Create/update data (form submit, login) |
| **Security & Size** | Visible in browser history/logs; length-limited | Hidden from URL; handles large payloads/files |

### 4. What is the Same-Origin Policy (SOP) in web browsers? Why is it dangerous if two frames from different origins share DOM access?

Answer: The **Same-Origin Policy (SOP)** is a browser security rule that allows a script from one **origin** (same `protocol + domain + port`) to read data only from pages of that exact same origin.

Why cross-origin DOM access is dangerous
- Suppose a student is logged into `https://exam.buet.ac.bd` in one tab/frame and opens an untrusted site `https://evil.com` in another frame.
- Without SOP, JavaScript inside `evil.com` could reach into the BUET frame's DOM, read sensitive grades, steal CSRF tokens, or submit unauthorized form actions using the student's active session.

### 5. Explain SQL Injection (SQLi) with a vulnerable query example, and show how Prepared Statements prevent it.

Answer: **SQL Injection (SQLi)** occurs when untrusted user input is concatenated directly into an SQL string, allowing an attacker to alter the query's logic and bypass authentication or steal data.



*Without parameterization, attacker input becomes executable SQL code inside the database query.*

Vulnerable query example
```php
// Vulnerable: direct string concatenation
$sql = "SELECT * FROM Users WHERE username = '" . $_POST['user'] . "' AND password = '" . $_POST['pass'] . "'";
```
- If the attacker enters `' OR '1'='1` as the username, the query becomes `SELECT * FROM Users WHERE username = '' OR '1'='1' ...`, which always evaluates to `TRUE` and logs in without a valid password.

How Prepared Statements (Parameterized Queries) prevent SQLi
```php
// Safe: Prepared Statement separates SQL structure from user data
$stmt = $pdo->prepare("SELECT * FROM Users WHERE username = ? AND password = ?");
$stmt->execute([$_POST['user'], $_POST['pass']]);
```
- The database compiles the SQL template first and treats `?` parameters strictly as **literal data**, never as executable SQL commands.

### 6. Differentiate between XSS (Cross-Site Scripting) and CSRF (Cross-Site Request Forgery), and state one mitigation for each.

Answer: **XSS** tricks the victim's browser into running attacker-injected JavaScript on a trusted site, whereas **CSRF** tricks an authenticated victim's browser into sending an unwanted request to a trusted site.



*In XSS, malicious script runs inside the victim's trusted browser session.*



*In CSRF, the attacker abuses the victim's existing authentication cookies to perform unauthorized actions.*

| Feature | XSS (Cross-Site Scripting) | CSRF (Cross-Site Request Forgery) |
|---|---|---|
| **How It Works** | Attacker injects malicious `<script>` into a vulnerable page | Attacker's site triggers a forged request (via form/img) using victim's cookies |
| **Trust Exploited** | User's trust in the website | Website's trust in the user's browser/cookies |
| **Mitigation** | **Output Encoding/Escaping** (e.g., `htmlspecialchars()`) + **CSP** | **Anti-CSRF Token** (random per-session token) + `SameSite=Strict/Lax` cookies |

### 7. Compare Symmetric Key Encryption vs. Asymmetric Key Encryption. Why does TLS use asymmetric encryption only during handshake and symmetric encryption for bulk data?

Answer: Symmetric encryption uses **one shared key** for both encryption and decryption, while asymmetric encryption uses a **public/private key pair**.

| Feature | Symmetric Encryption (e.g., AES) | Asymmetric Encryption (e.g., RSA, ECC) |
|---|---|---|
| **Keys Used** | Single shared secret key | Public key (encrypt) + Private key (decrypt) |
| **Speed** | Very fast (hardware-accelerated) | Very slow (heavy math operations) |
| **Key Distribution** | Hard to share the key securely first | Easy (public key can be shared openly) |

Why TLS combines both
- Asymmetric encryption is too slow for streaming megabytes of web data, so TLS uses it **only during the initial handshake** to verify the server's certificate and securely agree on a temporary session key.
- Once the session key is shared, TLS switches to fast **symmetric encryption (AES)** for all bulk data transfer.

### 8. What is a Firewall? Differentiate between Packet-Filtering Firewall, Stateful Inspection Firewall, and Web Application Firewall (WAF).

Answer: A **Firewall** is a network security device or software that monitors and filters incoming and outgoing traffic based on security rules.



*A firewall inspects traffic at the network boundary and blocks unauthorized packets or requests according to security policies.*

| Firewall Type | OSI Layer | How It Filters Traffic |
|---|---|---|
| **Packet-Filtering** | Layer 3 & 4 | Checks each packet independently by IP address, port, and protocol (no connection memory) |
| **Stateful Inspection** | Layer 3 & 4 | Tracks active connection states (e.g., TCP handshake) and allows return traffic automatically |
| **Web Application Firewall (WAF)** | Layer 7 (HTTP/HTTPS) | Inspects HTTP payloads to block web attacks like **SQL Injection**, **XSS**, and malicious bots |

---

## 9. Software Engineering

### 1. Compare the Waterfall model and Agile (Scrum) methodology. Which one is better suited for a university Exam Result Processing System with evolving academic rules, and why?

Answer: **Agile (Scrum)** is better suited for a university Exam Result Processing System with evolving academic rules because it welcomes requirement changes in short iterations instead of locking everything upfront.



*Agile delivers working software in short iterations so changing academic rules can be incorporated in upcoming sprints.*

| Feature | Waterfall Model | Agile (Scrum) |
|---|---|---|
| **Flow** | Linear and sequential (one phase after another) | Iterative and incremental (2–4 week Sprints) |
| **Requirement Changes** | Very hard and expensive after design phase | Flexible; changes can be added in the next Sprint |
| **Delivery** | Single delivery at the very end | Working software delivered after every Sprint |
| **Best For** | Fixed, unchanging requirements | Evolving requirements needing frequent feedback |

Why Agile fits the Exam Result System
- Academic grading policies, retake rules, and credit-calculation formulas can change between semesters.
- Scrum allows the Exam Controller Office to review working modules (like grade entry, GPA calculation, transcript PDF) every Sprint and adjust rules early.

### 2. Differentiate between Verification and Validation, and between Black-Box Testing and White-Box Testing.

Answer: **Verification** checks whether the software matches its specification (*"Are we building the product right?"*), while **Validation** checks whether it meets real user needs (*"Are we building the right product?"*).

**(a) Verification vs. Validation**

| Feature | Verification | Validation |
|---|---|---|
| **Focus** | Process & documents (static checking) | Actual running product (dynamic testing) |
| **Code Execution?** | No (reviews, walkthroughs, inspections) | Yes (executing test cases on the app) |

**(b) Black-Box vs. White-Box Testing**

| Feature | Black-Box Testing | White-Box Testing |
|---|---|---|
| **Internal Code Knowledge** | Not needed (tests inputs and outputs only) | Full access to source code and logic paths |
| **Who Performs It** | QA testers / end users | Developers (e.g., unit tests, branch coverage) |

### 3. Distinguish between Unit Testing, Integration Testing, System Testing, Regression Testing, and User Acceptance Testing (UAT).

Answer: These five testing levels verify software from individual functions up to final user sign-off.

- **Unit Testing:** Tests a single function or module in isolation (e.g., testing `calculateGPA()`).
- **Integration Testing:** Tests how combined modules interact together (e.g., Result module fetching data from Course and Student tables).
- **System Testing:** Tests the complete, integrated application end-to-end against all functional and non-functional requirements.
- **Regression Testing:** Re-runs existing tests after a code change or bug fix to ensure old features did not break.
- **User Acceptance Testing (UAT):** Final testing by the actual client/end-users (e.g., Exam Controller staff) before production launch.

### 4. Draw a Use Case Diagram and a Class Diagram for a University Course Registration & Grade Submission System.

Answer: Below are the ASCII Use Case Diagram and Class Diagram for the system.

**(a) Use Case Diagram**
```text
             +-----------------------------------------------+
             |   Course Registration & Grade System          |
             |                                               |
  Student ---+---> ( Register for Courses )                  |
             |---> ( View Published Grades )                 |
             |                                               |
  Faculty ---+---> ( Submit Course Marks / Grades )          |
             |                                               |
Exam Officer +---> ( Verify & Publish Results )              |
             +-----------------------------------------------+
```

**(b) Class Diagram**
```text
+-------------------+       1       * +--------------------+
|      Student      |---------------->|    Registration    |
+-------------------+                 +--------------------+
| - studentId: str  |                 | - regId: int       |
| - name: str       |                 | - semester: str    |
+-------------------+                 | - grade: str       |
| + register()      |                 +--------------------+
| + viewGrades()    |                 | + submitGrade()    |
+-------------------+                 +--------------------+
                                                * ^
                                                  | 1
+-------------------+       1       * +--------------------+
|      Faculty      |---------------->|       Course       |
+-------------------+                 +--------------------+
| - facultyId: str  |                 | - courseId: str    |
| - name: str       |                 | - title: str       |
+-------------------+                 | - credit: float    |
| + enterMarks()    |                 +--------------------+
+-------------------+
```

### 5. What are Coupling and Cohesion in software design? Why is "High Cohesion and Low Coupling" desirable?

Answer: **Cohesion** measures how closely related the responsibilities inside a single module are, while **Coupling** measures how strongly one module depends on other modules.

- **High Cohesion** means each class or module focuses on one clear job (for example, `GradeCalculator` only calculates grades, instead of also sending emails and printing PDFs).
- **Low Coupling** means modules interact through clean, minimal interfaces without depending on each other's internal details.

Why High Cohesion and Low Coupling are desirable
- Changing one module (e.g., updating email templates) does not break unrelated modules (e.g., GPA calculation).
- Code becomes much easier to test, debug, reuse, and maintain over time.
