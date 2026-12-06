# Final Project

## Move-in packing priority
This app will help the user sort their items 
by which items they should pack or unpack first,
and visually show them the steps the sorting algorithm took, 
as well as showing them the final sorted items

## Computational Thinking

### Decomposition
The app should be split into an item class, \
a handler class where calculating item priority and sorting should be managed, \
and a main GUI class for handling gradio and user input and display

### Pattern recognition
The input of items will need to be repeatable to the user can add as many items as necessary. \
By the nature of recursive sort, the halving will repeat. \
The merging will be done through repeated comparison of 2 pointers. \
The sorting itself should be repeatable 
so the user can add new items and sort again without relaunching the app

### Abstraction
User should be shown controls such as a way to input items and their attributes, 
ways to step forward or backward in the sorting animation. \
The user should be shown instructions when they input an invalid input \
'Back end' stuff like priority calculation code or sorting code, or GUI code should be hidden.

### Algorithmic design
The UI should allow the user to input items with their attributes and input information about packing/unpacking, click a button to begin the sort. \
The app should add these items to a list, calculate each items score, and then call the sorting algorithm 
which will save each step the algorithm took to complete the sort. \
The app will then display the sorted order and the steps that were taken while sorting.

```mermaid
flowchart TD
    A[User adds Items] --> B[User selects Mode and Max Weight]
    B --> C[Clicks Sort]
    C --> D[Computes priority score for each item]
    D --> E[Merge sort runs and records steps]
    E --> F[Render visual stage]
    F --> G{user clicks Prev or Next step}
    G --> |Next Step| H[increment step and re-render current step visual]
    G --> |Previous Step| I[decrement step and re-render current step visual]
    G --> |Sort button| D
```

## Merge Sort
I have chose to use merge sort for this algorithm because it is a stable sorting algorithm,
and because the merging will be clearer to display to the user, 
instead of quick sorts pivots which could become confusing when displayed to the user.

## Demo
See Demo Screenshots folder for screenshots of a demo run.

## Testing
See Demo Screenshots folder for screenshot of edge case tests.

**Tried creating a new item with an invalid label (whitespaces):** \
Tells the user to input a valid label.

**Tried creating a new item with an invalid weight (0):** \
Tells the user to input a valid weight.

**Tried creating a new item with an invalid fragility (greater than 5):** \
Safely adds the item with max(5) fragility.

**Tried sorting with an invalid max weight (less than heaviest item):** \
Tells the user to input a valid max weight.

**Tried sorting with not enough items (less than 2):** \
Tells the user to add enough items.

**Tried sorting when packing mode wasn't selected:** \
Tells the user to select a packing mode.

**Tried sorting items with the same name:** \
Properly sorts items.

**Tried sorting large amounts of items:** \
Properly sorts items and wraps the visual objects so they don't clip out of bounds.

**Tried sorting an item with a large name:** \
Properly sorts item and wraps text and changes width of visual object so they don't clip out of bounds.

**Tried sorting two items with the same priority score:** \
Properly sorts items stably.

**Tried sorting items that were already sorted:** \
Still shows sorting steps.

**Tried re-sorting with different packing mode and max weight after items had already been sorted:** \
Properly re-sorts items.

**Tried adding another item after sorting and then re-sorting:** \
Properly re-sorts items including the new item.

**Tried clicking previous step on step 1:** \
Remained on step 1 with no index error or negative index.

**Tried clicking next step on final step:** \
Remained on the final step with no index error.

**Tried clicking previous step and next step before sorting:** \
Tells the user to sort items to generate steps.

**Tried rapid clicking sort, next step, and previous step buttons:** \
App remained working and all state updates remained in sync.

## Steps To Run (local)

### prerequisites
Python 3.10 or newer with 'pip' installed on machine
Git (optional if downloading from repository on GitHub)

### Get Project Files
Choose either option below to get the files onto your local machine

**Option 1:** \
Clone the repo with Git
```commandline
git clone https://github.com/Squacky-dev/QueensU-CISC121.git
cd "QueensU-CISC121/Final Project"
```

**Option 2:** \
Go to
https://github.com/Squacky-dev/QueensU-CISC121/tree/main/Final%20Project
and download the repository as a ZIP file,
and then extract it on your local machine

### Set up Virtual Environment
open Windows PowerShell and type
```commandline
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### Install Dependencies
Make sure requirements.txt is present in the Final Project directory on your machine
```commandline
pip install -r requirements.txt
```

### Run the App
```commandline
python app.py
```
Open the local URL printed in your terminal in your web browser

## Render Web Service Link
open the below link in your browser to run the app through Renders Web Service \
https://move-in-packing-priority-sorter-queensu.onrender.com

## Author & Acknowledgement

### Author
Joseph Wetmiller \
CISC 121 - Queen's University (Fall 2026)

### Acknowledgements
**Python 3.15** \
**Pycharm 2026.2.2** 

**gradio Documentation** - referenced for building interactive GUI interface and for gr.html. \
https://gradio.app/docs/gradio/blocks \
https://gradio.app/guides/custom-HTML-components \
**python Documentation** - general use \
https://docs.python.org/3/ \
**stack overflow** - general debugging and gradio html \
https://stackoverflow.com/questions