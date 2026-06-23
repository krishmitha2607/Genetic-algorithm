---
id: p_general_GA
aliases: []
tags: []
authors:
  - Bushra Alhijawi
  - Arafat Awajan
date: 2023
source:
  - ./../assets/General_GA_2.pdf
title: Genetic algorithms - theory, genetic operators, solutions,  and applications
---


# Working

1. GA works on a population consisting of individuals (i.e., fixed bit stings).
1. GA selects a  parent pool from the population based on selection criteria  to prepare the next generation.
1. The crossover and mutation  operators supply the population with new candidates.
1. The  crossover operator produces new children (i.e., ofsfpring) by  exchanging partial bit strings and inverting bits between two  distinct parents.
1. The mutation operator may flip some genes  of the new children.
1. GA evaluates each individual using a  fitness function.
1. In the last generation, the fittest individual  is considered the optimal solution


# Terms

* **Population**:
  A population is a set of candidate solutions.

* **Chromosome/individual**:
  A chromosome/individual is a candidate solution.

  * Each chromosome consists of a set of **genes** and their **alleles**.
  * A **gene** is one element position of a chromosome, which may be a single bit or a short block of adjacent bits.
  * An **allele** is the gene’s value of a particular chromosome.

* **Initialization**:
  The first process in GA, responsible for preparing the initial population.

  * The GA fills the population with random candidate solutions (i.e., individuals).

* **Evaluation**:
  The process of determining the fitness level of an individual.

  * GA uses a problem-dependent **fitness function**.
  * This operation is triggered once a new individual is produced.

* **Selection**:
  The process of selecting parents for the crossover operation.

  * Simplest technique: based on fitness value — better solutions have a higher probability of being selected than worse ones.
  * Other selection techniques exist (e.g., tournament selection, roulette wheel).

* **Crossover**:
  A recombination process responsible for producing new offspring.

  * Variations of crossover exist (e.g., single-point, two-point, uniform crossover).

* **Mutation**:
  A random deformation of an individual with a specified probability.
  * Different variations of mutation are possible (e.g., bit flip, swap mutation).

* **Replacement**:
  The operation responsible for preparing the population for the next generation.

  * Basic technique: select the fittest individuals of the current generation (parents + offspring).
  * Other replacement techniques exist.

* **Stop criteria**:
  Specifies when to terminate the GA and select the final solution.

  * Reaching the maximum number of generations.
  * Finding an individual with a fitness value lower/higher than a threshold.



