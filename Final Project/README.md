# Final Project

## Move-in packing priority

### Decomposition 

The app should be split into an item class, 
a handler class where calculating item priority and sorting should be managed, 
and a main GUI class for handling gradio and user input and display

### Pattern recognition
The input of items will need to be repeatable to the user can add as many items as necessary.
By the nature of recursive sort, the halving will repeat.
The merging will be done through repeated comparison of 2 pointers.

### Abstraction
User should be shown controls such as a way to input items and their attributes, 
ways to step forward or backward in the sorting animation.
'Back end' stuff like priority calculation code or sorting code should be hidden.

### Algorithmic design
The UI should allow the user to input items with their attributes and click a button to begin the sort.
The app should add these items to a list and then call the sorting algorithm which will save steps.
The app will then display the sorted order and the steps that were taken while sorting.

## Merge Sort
I have chose to use merge sort for this algorithm because it is a stable sorting algorithm,
and because the merging should be clearer to display to the user, 
instead of quick sorts pivots which could become confusing when displayed to the user.

## Demo
See Demo Screenshots folder for screenshots of a demo run and screenshots of some edge case tests.