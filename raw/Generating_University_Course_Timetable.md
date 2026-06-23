---
id: Generating_University_Course_Timetable
aliases: []
tags: []
related_sources: ./../assets/An_effective_hybrid_algorithm_for_university_cours.pdf, https://people.cs.nott.ac.uk/pszrq/data.htm
source: ./../assets/Generating_University_Course_Timetable_Using_Genetic_Algorithms_and_Local_Search.pdf
---

## Tasks

- [x] Find the dataset used in the paper
- [ ] Read other papers to find examples of generated timetables
- [x] Understand the metrics used to define performance in the paper


## Metrics

From paper:

> Fitness Function: The algorithm assigns fitness value for each timetable.
> The fitness indicates how much the timetable violates the soft constraints given in the definition of the timetable problem
> The proposed method minimises the value of this fitness function.
> So the lower f(T) values means a better solution. 





## Datasets

- The paper uses a standard benchmark dataset introduced in its 13th reference (in related_sources)
- This dataset was created for the International Timetabling Competition (2002-2003)
    - is an abstraction of a real-world timetabling problem from Napier University in Edinburgh.


### characteristics
  
Key characteristics of the dataset are:

* 20 instances in total.
* A fixed schedule of 45 timeslots (5 days with 9 timeslots each).
* The number of events (classes) ranges from 350 to 440 per instance.
* The number of students ranges from 200 to 300 per instance.
* The number of rooms is around 10 per instance.

