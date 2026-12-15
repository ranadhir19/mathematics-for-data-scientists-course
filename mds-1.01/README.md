# MDS 1.01 — Vectors and Matrices as Data Machinery

Module 1, Linear algebra: the language of data. Topic 1 of Mathematics
for Data Scientists — The Complete Course (free, on The Architect's AI
Workshop).

Companion repository: https://github.com/ranadhir19/mathematics-for-data-scientists-course

## The idea

A dataset is a matrix: rows are records, columns are features. A record
is a vector, a similarity between two records is a dot product, and a
model is a transformation applied by matrix multiplication. This topic
teaches that machinery on small numbers first — computed by hand, then
checked in Python and NumPy, because in this course the hand result and
the code result must agree.

## The four parts

- Part 1, Learning Session: one fictional dataset read three ways — as
  a table, as a matrix, and as points and vectors.
- Part 2, Whiteboard: a dot product and a matrix–vector product
  computed by hand in full, then read as a similarity score and as
  scoring rules.
- Part 3, Coding Session: every whiteboard number rebuilt in NumPy,
  plus a first look at why the order of matrix multiplication matters.
- Part 4, Tutorial: three plain-language data tasks to express as
  matrix operations, by hand and in code. The exercise is in
  `exercise.md`; the starter code is `starter.py`; the worked
  reference is `reference_solution.py`.

## The fictional teaching dataset

Four fictional learners in a fictional practice programme, two features
each: study hours in a week, and a practice-quiz score. As a matrix, in
the order hours then score: row one is 2 and 80; row two is 3 and 90;
row three is 5 and 70; row four is 4 and 85. Shape: 4 rows, 2 columns.
Column sums: 14 hours and 325 score points. Column means: 3.5 hours
and 81.25 points. It is a fictional composite created for teaching.

## Checking the material

Run `python3 validate.py` in this folder's parent workflow — the
validator in this folder checks that the required files are present,
that the Python artefacts compile, and that the reference solution
prints exactly the numbers the lessons teach.
