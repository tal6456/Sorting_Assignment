# Data Structures - Assignment 1

**Student Name:** Tal Rochberg 208871996

## Selected Algorithms
For this assignment, I chose the following sorting algorithms to compare different time complexities and behaviors under various conditions:
1. **Insertion Sort** (ID: 3) - Expected $O(n^2)$ average/worst case, but $O(n)$ best case.
2. **Merge Sort** (ID: 4) - Expected $O(n \log n)$ in all cases.
3. **Quick Sort** (ID: 5) - Expected $O(n \log n)$ average case, $O(n^2)$ worst case.

**Note on Input Sizes:** Following the professor's note, I limited the maximum array size in my experiments to `n = 5,000`. Since Insertion Sort operates at a time complexity of $O(n^2)$, running it on an array of $1,000,000$ elements would require approximately $10^{12}$ operations. In Python, this is computationally impractical and would take an unreasonable amount of time. Therefore, the comparison focuses on smaller input sizes where the divergence in growth rates is already clearly visible.

---

## Part B: Random Arrays Experiment

![Result 1 - Random Arrays](result1.png)

### Explanation of Results (Random Arrays):
The graph clearly demonstrates the theoretical differences in time complexity. 
* **Insertion Sort** grows quadratically ($O(n^2)$), as seen by the steep curve. As the array size increases to 5,000, its runtime becomes significantly longer than the others (approaching 0.7 seconds).
* **Merge Sort** and **Quick Sort** scale much better ($O(n \log n)$), appearing almost flat on this scale. They handle 5,000 elements in a fraction of a second, showcasing the absolute necessity of efficient algorithms for large inputs.

---

## Part C: Nearly Sorted Arrays Experiment (5% Noise)

![Result 2 - Nearly Sorted 5% Noise](result2_5percent.png)

### Explanation of Results (Nearly Sorted Arrays):
When the input array is nearly sorted (only 5% noise), the performance dynamics change completely:
1. **Insertion Sort** shows a dramatic improvement (dropping from ~0.7s to ~0.09s for 5,000 elements). Because its inner loop only shifts elements that are out of order, the minimal noise allows it to approach its best-case linear time complexity $O(n)$.
2. **Merge Sort** remains consistently fast and stable, as its divide-and-conquer strategy inherently takes $O(n \log n)$ regardless of the input's initial order.
3. **Quick Sort** performs slightly worse or shows higher variance here compared to random arrays. This is because my implementation selects the *last element* as the pivot. In a nearly sorted array, the last element is often the maximum value, leading to highly unbalanced partitions (one sub-array of size $n-1$, and one of size $0$). This structural vulnerability pushes Quick Sort towards its $O(n^2)$ worst-case scenario.
