import gradio as gr
class GUI:
    def __init__(self):
        self.handler = ItemHandler() #initialized the item handler
        with gr.Blocks() as demo:
            #adds a title for the GUI
            gr.Markdown("# Move-In Packing Priority")
            gr.Markdown("Add items, choose your packing/unpacking mode and max carry weight, then sort.")

            with gr.Row():
                # splits the display into 2 rows, one for input and one for sorting display
                with gr.Column():
                    #Input Section
                    gr.Markdown("### 1. Add an Item") #adds a title for this section
                    labelInput = gr.Textbox( #allows the user to input the label of the item
                        label="Item Label",
                        placeholder="e.g. Books",
                    )
                    with gr.Row():
                        #allows the user to input the weight of the item
                        weightInput = gr.Number(
                            label="Weight",
                            value=None,
                            minimum = 0)
                        #allows the user to select the fragility of the item from 1-5
                        fragilityInput = gr.Slider(
                            label="Fragility(1 = Sturdy, 5 = Very Fragile)",
                            minimum = 1,
                            maximum = 5,
                            step = 1)

                    with gr.Row():
                        #allows the user to interact with add the item and clear the items
                        addBtn = gr.Button("Add Item")
                        clearBtn = gr.Button("Clear Items")

                    gr.Markdown("### Current Items") #adds a title
                    #adds a table to display the current items to the user
                    itemsTable = gr.DataFrame(
                        headers=["Label", "Weight", "Fragility"],
                        datatype=["str", "number", "number"],
                        interactive=False
                    )

                    #Packing Settings section
                    gr.Markdown("### 2. Packing Settings") #adds a title for this section
                    with gr.Row():
                        #allows the user to choose whether they are packing or unpacking
                        modeInput = gr.Radio(
                            label="Are you packing or unpacking?",
                            choices=["Packing", "Unpacking"]
                        )
                        #allows the user to input the max weight they can carry
                        maxWeightInput = gr.Number(
                            label="Max weight you can carry in one go?",
                            minimum=0
                        )
                    with gr.Row():
                        #allows the user to sort the items
                        sortBtn = gr.Button("Sort Items")

                    #adds a text box to display information to the user
                    #(such as whether they have not added a valid label)
                    statusBox = gr.Textbox(
                        label="Input / Sort Status",
                        value="No items added yet",
                        interactive=False
                    )

                with gr.Column():
                    gr.Markdown("## Sorting Visualization") #creates a title for this section

                    with gr.Row():
                        #allows the user to see the previous step in the sort
                        prevBtn = gr.Button("Previous Step")
                        #allows the user to see the next step in the sort
                        nextBtn = gr.Button("Next Step")
                        #allows the user to see what step they are on and how many steps there are
                        stepCounter = gr.Markdown("Step 0 of 0")

                    with gr.Row():
                        #HTML for visualizing steps in the sort
                        visualStage = gr.HTML("<p>Click <b>Sort Items</b> to generate merge steps.</p>")

                    with gr.Row():
                        gr.Markdown("### Final Ordered List") #title for this section

                    with gr.Row():
                        #adds a table to display the final list of items
                        finalTable = gr.DataFrame(
                            headers=["Order", "Label", "Priority Score", "Weight", "Fragility"],
                            interactive=False
                        )

            #This is triggered when addBtn is clicked
            addBtn.click(
                fn=self.add_item,
                inputs=[labelInput, weightInput, fragilityInput],
                outputs=[itemsTable, statusBox, labelInput, weightInput, fragilityInput]
            )

            #This is triggered when clearBtn is clicked
            clearBtn.click(
                fn=self.clear_items,
                inputs=None,
                outputs=[itemsTable,statusBox]
            )

            #This is triggered when sortBtn is clicked
            sortBtn.click(
                fn=self.sort_items,
                inputs=[modeInput, maxWeightInput],
                outputs=None #will be changed when button logic is added
            )

            #This is triggered when prevBtn is clicked
            prevBtn.click(
                fn=self.on_prev_step,
                inputs=None, #will be changed when functionality is added
                outputs=None, #will be changed when functionality is added
            )

            #This is triggered when nextBtn is clicked
            nextBtn.click(
                fn=self.on_next_step,
                inputs=None, #will be changed when functionality is added
                outputs=None, #will be changed when functionality is added
            )



        demo.launch()

    def add_item(self, label, weight, fragility):
        # Validate and append a new item, and then clear the input fields.

        if label == "":
            return (
                self.convert_items(),
                "Please enter an item label before adding.",
                gr.skip,
                gr.skip,
                gr.skip
            )
        cleanLabel = label.strip()

        if weight is None or weight == 0.0:
            return (
                self.convert_items(),
                "Please enter a weight greater than 0.",
                gr.skip,
                gr.skip,
                gr.skip
            )

        self.handler.add_new_item(cleanLabel, weight, fragility)
        return (
            self.convert_items(),
            f"Added '{cleanLabel}' ({len(self.handler.get_items())} total item(s)).",
            "",     # reset label Textbox
            None,   # reset weight Number
            1,      # reset fragility slider to 1
            )

    def clear_items(self):
        # reset the items list and preview table
        self.handler.clear_items()
        return (
            [], "Cleared all items."
        )

    def sort_items(self):
        pass

    def on_prev_step(self, steps, index):
        pass

    def on_next_step(self, steps, index):
        pass

    def convert_items(self):
        #returns all items label,weight, and fragility to be displayed
        items = self.handler.get_items()
        return [[item.get_label(), item.get_weight(), item.get_fragility()]
                for item in items]


class Item:
    def __init__(self, label, weight, fragility):
        #upon creation of each object, a constant private label, weight, and fragility is set
        self.__LABEL = label
        self.__WEIGHT = weight
        self.__FRAGILITY = fragility
        self.__PRIORITY = 0

    def get_label(self):
        #gets the label of the item
        return self.__LABEL

    def get_weight(self):
        #gets the weight of the item
        return self.__WEIGHT

    def get_fragility(self):
        #gets the fragility of the item
        return self.__FRAGILITY

    def get_priority(self):
        return self.__priority

    def set_priority(self, priority):
        self.__priority = priority

class ItemHandler:
    def __init__(self, maxWeight=50, packing=True):
        #upon creation of object, an empty list is created to represent the list of items and sorted items
        #A maxWeight variable is also created to represent the max weight someone can carry
        #A packing variable is also created to represent whether they are packing or unpacking
        self.__items = []
        self.__sortedItems = []
        self.__maxWeight = maxWeight
        self.__packing = packing

    def clear_items(self):
        #removes all the stored items
        self.__items = []

    def add_new_item(self, label, weight, fragility):
        #adds an item to items given its attributes
        self.__items.append(Item(label, weight, fragility))

    def item_to_snapshot(self, item):
        # converts the given item to a dictionary of relevant information so the snapshots are not a shared reference
        return {
            "label": item.get_label(),
            "score": item.get_priority(),
            "weight": item.get_weight(),
            "fragility": item.get_fragility()
        }

    # def add_item(self, item):
    #     #adds a given item to the list of items
    #     self.__items.append(item)

    def calculate_item_priority(self, item):
        weight = item.get_weight()
        fragility = item.get_fragility()
        #gets the weight and fragility of the passed in item

        weight = min(weight/self.__maxWeight, 1.0)
        #this assigns a value for weight between 0.0 and 1.0
        #based on how much of the total weight that can be carried is used by the item

        fragility = (fragility-1.0)/4.0
        #this assigns a value for fragility between 0.0 and 1.0
        #based on a 1-5 fragility ranking system (1: not fragile,5: super fragile)

        priorityScore = 100*(0.60*fragility + 0.40*(1.0-weight))
        #defines the priority score from 1-100
        #where fragility is 60% important and weight is 40% important
        #This definition allows us to sort by
        #ascending for packing order(heavier, less fragile items first)
        #descending for the unpacking order (lighter, more fragile items first)

        item.set_priority(priorityScore)

    def merge_sort(self, arr, steps):
        length = len(arr)
        if length <= 1:
            #base case
            return arr

        mid = length//2
        #splits the array in half
        left = self.merge_sort(arr[:mid], steps)
        right = self.merge_sort(arr[mid:], steps)

        return self.merge(left, right, steps)


    def merge(self, left, right, steps):
        result = []
        #new array is created
        i = j = 0
        while i < len(left) and j < len(right):
        # goes through elems in left and right
            leftItem = left[i]
            rightItem = right[j]
            leftScore = leftItem.get_priority()
            rightScore = rightItem.get_priority()
            #gets the priority scores for the current elements

            #record the comparison before choosing (GUI)
            steps.append({
                "event": "compare",
                "caption": f"Comparing '{leftItem.get_label()}' ({leftScore})"
                           f" vs '{rightItem.get_label()}' ({rightScore})",
                "comparing": [leftItem.get_label(), rightItem.get_label()],
                "placedLabel": None,
                "index": steps[-1].get("index")+1
            })

            if self.__packing:
            #changes whether sorting in ascending or descending depending on packing
                if (leftScore <= rightScore):
                    chosen = leftItem
                    i += 1
                else:
                    chosen = rightItem
                    j += 1
            else:
                if (leftScore >= rightScore):
                    chosen = leftItem
                    i += 1
                else:
                    chosen = rightItem
                    j += 1

            result.append(chosen)

            #record the placement of the item (GUI)
            steps.append({
                "event": "place",
                "caption": f"Placed '{chosen.get_label()}' ({chosen.get_priority()})",
                "comparing": None,
                "placedLabel": chosen.get_label(),
                "index": steps[-1].get("index")+1
            })


        # result.extend(left[i:])
        # result.extend(right[j:])

        while i < len(left):
            #drains the remaining elements from left
            chosen = left[i]
            i += 1
            result.append(chosen)

            #records each placement while draining (GUI)
            steps.append({
                "event": "place",
                "caption": f"Right half finished, placed remaining '{chosen.get_label()}' ({chosen.get_priority()})",
                "comparing": None,
                "placedLabel": chosen.get_label(),
                "index": steps[-1].get("index")+1
            })

        while j < len(right):
            #drains the remaining elements from right
            chosen = right[j]
            j += 1
            result.append(chosen)

            #records each placement while draining (GUI)
            steps.append({
                "event": "place",
                "caption": f"Left half finished, placed remaining '{chosen.get_label()}' ({chosen.get_priority()})",
                "comparing": None,
                "placedLabel": chosen.get_label(),
                "index": steps[-1].get("index")+1
            })

        self.__sortedItems = result
        return result

    def get_items(self):
        #gets the list of items
        return self.__items

    def set_packing(self, packing):
        #set whether packing(true) or unpacking(false)
        self.__packing = packing

    def set_max_weight(self, maxWeight):
        #set the max weight
        self.__maxWeight = maxWeight

    def get_sortedItems(self):
        #get the list of sorted items
        return self.__sortedItems
