import gradio as gr
import os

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
                            minimum = 0,
                            placeholder="kg"
                        )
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
                            minimum=0,
                            placeholder="kg"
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

                    stepsState = gr.State([]) #lets the GUI keep track of the list of steps
                    stepIndexState = gr.State(0) #lets the GUI keep track of the current step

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
                outputs=[stepsState, stepIndexState, stepCounter, visualStage, finalTable, statusBox]
            )

            #This is triggered when prevBtn is clicked
            prevBtn.click(
                fn=self.on_prev_step,
                inputs=[stepsState, stepIndexState],
                outputs=[stepIndexState, stepCounter, visualStage]
            )

            #This is triggered when nextBtn is clicked
            nextBtn.click(
                fn=self.on_next_step,
                inputs=[stepsState, stepIndexState],
                outputs=[stepIndexState, stepCounter, visualStage]
            )

        demo.launch(
            server_name="0.0.0.0",
            server_port=int(os.environ.get("PORT", 7860))
        )

    def add_item(self, label, weight, fragility):
        # Validate and append a new item, and then clear the input fields.

        cleanLabel = label.strip()
        if cleanLabel == "":
            return (
                self.convert_items(),
                "Please enter an item label before adding.",
                label,
                weight,
                fragility
            )

        if weight is None or weight <= 0.0:
            return (
                self.convert_items(),
                "Please enter a weight greater than 0.",
                label,
                weight,
                fragility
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

    def sort_items(self, packing, maxWeight):
        if len(self.handler.get_items()) < 2:
            #if there are less than 2 items
            counter, html = self.render_step_visualization([], 0)
            return [], 0, counter, html, [], "Add at least 2 items before sorting."

        lowestMaxWeight = self.handler.get_lowest_max_weight()
        if maxWeight < lowestMaxWeight or maxWeight == None:
            #if max weight is less than the heaviest item (i.e. they are unable to carry all the items)
            counter, html = self.render_step_visualization([], 0)
            return [], 0, counter, html, [], f"Enter a max carry weight greater than {lowestMaxWeight}."

        if packing == None:
            #if user does not select whether they are packing or unpacking
            counter, html = self.render_step_visualization([], 0)
            return [], 0, counter, html, [], "Chose whether you are packing or unpacking"

        #set packing and max weight
        self.handler.set_max_weight(maxWeight)
        self.handler.set_packing(packing)

        #calculates all the item priorities
        self.handler.calculate_items_priorities()

        #returns the result array into result, and steps into steps
        result, steps = self.handler.merge_sort(self.handler.get_items(),[])
        finalItems = [
            #the index, label, priority, weight, and fragility of the sorted items in a table for finalTable
            [i, item.get_label(), round(item.get_priority(), 1), item.get_weight(), item.get_fragility()]
            for i, item in enumerate(result, start=1)
        ]
        counter, html = self.render_step_visualization(steps, 0)
        return steps, 0, counter, html, finalItems, f"Sorted {len(finalItems)} item(s) in {len(steps)} steps."

    def on_prev_step(self, steps, index):
        if not steps:
            #if the user hasn't asked to sort the items
            counter, html = self.render_step_visualization([],0)
            return 0, counter, html
        prevIndex = max(0, index-1) #makes it so you cant go to a negative index
        counter, html = self.render_step_visualization(steps, prevIndex) #displays the previous step
        return prevIndex, counter, html

    def on_next_step(self, steps, index):
        if not steps:
            #if the user hasn't asked to sort the items
            counter, html = self.render_step_visualization([],0)
            return 0, counter, html
        nextIndex = min(len(steps)-1, index+1) #to prevent going over the max steps
        counter, html = self.render_step_visualization(steps, nextIndex) #displays the next step
        return nextIndex, counter, html


    def render_step_visualization(self, steps, index):
        if not steps:
            #if the user has not yet sorted the cards
            return "Step 0 of 0", "<p>Click <b>Sort Items</b> to generate merge steps.</p>"

        #make sure index doesn't overflow
        index = max(0, min(index, len(steps)-1))
        step = steps[index]

        #updates the step counter
        counter = f"Step {index+1} of {len(steps)}"

        placedLabel = step.get("placedLabel")
        event = step.get("event")
        cardsMergedHTML = []
        cardsComparedHTML = []

        for pos, item in enumerate(step.get("mergedSoFar", []), start=1):
            #loops through all of the placed cards
            label = item["label"]
            if (label == placedLabel):
                card = self.build_html_card(item, f"Slot #{pos}: Just Placed", "placed")
            else:
                card = self.build_html_card(item, f"Slot #{pos}", "default")

            cardsMergedHTML.append(card)

        for item in step.get("comparingItems", []):
            #loops through items currently being compared or have been compared but not placed
            if (event == "compare"):
                card = self.build_html_card(item, "Comparing", "comparing")
            else:
                card = self.build_html_card(item, "Waiting", "default")

            cardsComparedHTML.append(card)

        #if there are cards in this section that need to be displayed
        if cardsMergedHTML:
            #creates a container for the merged cards so they don't overflow off of the screen
            cardsMergedContainer = (
                "<div style='box-sizing: border-box; display: flex; flex-direction: row;"
                "flex-wrap: wrap; gap: 10px; margin-top: 8px; width: 100%;'>"
                + "".join(cardsMergedHTML)
                + "</div>"
            )
        else:
            cardsMergedContainer = "No items merged yet at this step."

        #if there are cards in this section that need to be displayed
        if cardsComparedHTML:
            #creates a container for the compared or waiting cards so they don't overflow off the screen
            cardsComparedContainer = (
                "<div style='box-sizing: border-box; display: flex; flex-direction: row;"
                "flex-wrap: wrap; gap: 10px; margin-top: 8px; width: 100%;'>"
                + "".join(cardsComparedHTML)
                + "</div>"
            )
        else:
            cardsComparedContainer = "No active comparison or waiting items at this step."

        caption = step.get("caption")
        #displays the caption up top, then the merged cards, then the currently comparing or waiting cards
        html = f"""
        <div style="box-sizing: border-box; width: 100%; max-width: 100%;
         border: 1px solid #cbd5e1; border-radius: 12px; padding: 14px;">
            <div style="font-size: 14px; font-weight: 600;">{caption}</div>
            
            <div style="font-size: 13px; font-weight: 700; color: #cbd5e1;">Merged So Far</div>
            {cardsMergedContainer}
            
            <div style="font-size: 13px; font-weight: 700; color: #cbd5e1; margin-top: 16px;"> 
            Active Comparison / Waiting</div>
            {cardsComparedContainer}
        </div>
        """

        return counter, html

    def build_html_card(self, item, badge, state = "default"):
        if state == "placed":
            borderColor = "#22c55e"  # "#16a34a"
            backgroundColor = "#14532d"  # "#dcfce7"
        elif state == "comparing":
            borderColor = "#f5930b"  # "#d97706"
            backgroundColor = "#78350f"  # "#fef3c7"
        else:
            borderColor = "#94a3b8"  # "#2f2d2e"
            backgroundColor = "#1e293b"  # "#686a6c"

        return (
            #creates a card
            f"""
        <div style="
            border: 2px solid {borderColor};
            background-color: {backgroundColor};
            box-sizing: border-box;
            overflow-wrap: anywhere;
            border-radius: 10px;
            padding: 10px 14px;
            min-width: 80px;
            max-width: 145px;

        ">
            <div style="font-size: 12px; font-weight: 600;">{badge}</div>
            <div style="font-size: 15px; font-weight: 700; margin: 4px 0;">{item["label"]}</div>
            <div style="font-size: 12px;">Score: <b>{item["score"]:.1f}</b></div>
            <div style="font-size: 12px;">Wt: {item["weight"]} | Frag: {item["fragility"]}</div>
            </div>
        """
        )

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
    def __init__(self, maxWeight=50, packing="Packing"):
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

    def get_lowest_max_weight(self):
        #gets the weight of the heavies item
        return max([item.get_weight() for item in self.__items])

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

    def calculate_items_priorities(self):
        for item in self.__items:
            self.calculate_item_priority(item)

    def merge_sort(self, arr, steps):
        length = len(arr)
        if length <= 1:
            #base case
            return arr, steps

        mid = length//2
        #splits the array in half
        left, _ = self.merge_sort(arr[:mid], steps)
        right, _ = self.merge_sort(arr[mid:], steps)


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
                "caption": f"[{self.__packing}]Comparing '{leftItem.get_label()}' ({leftScore:.1f})"
                           f" vs '{rightItem.get_label()}' ({rightScore:.1f})",
                "comparing": [leftItem.get_label(), rightItem.get_label()],
                "comparingItems": [self.item_to_snapshot(leftItem), self.item_to_snapshot(rightItem)],
                "placedLabel": None,
                "mergedSoFar": [self.item_to_snapshot(i) for i in result]
            })

            # noinspection PyUnreachableCode
            if (self.__packing == "Packing"):
            #changes whether sorting in ascending or descending depending on packing
                if (leftScore <= rightScore):
                    chosen = leftItem
                    other = rightItem
                    i += 1
                else:
                    chosen = rightItem
                    other = leftItem
                    j += 1
            else:
                if (leftScore >= rightScore):
                    chosen = leftItem
                    other = rightItem
                    i += 1
                else:
                    chosen = rightItem
                    other = leftItem
                    j += 1

            result.append(chosen)

            #record the placement of the item (GUI)
            steps.append({
                "event": "place",
                "caption": f"Placed '{chosen.get_label()}' ({chosen.get_priority():.1f})",
                "comparing": None,
                "comparingItems": [self.item_to_snapshot(other)],
                "placedLabel": chosen.get_label(),
                "mergedSoFar": [self.item_to_snapshot(i) for i in result]
            })

        while i < len(left):
            #drains the remaining elements from left
            chosen = left[i]
            i += 1
            result.append(chosen)

            #records each placement while draining (GUI)
            steps.append({
                "event": "place",
                "caption": f"Right half finished, placed remaining '{chosen.get_label()}' ({chosen.get_priority():.1f})",
                "comparing": None,
                "comparingItems": [],
                "placedLabel": chosen.get_label(),
                "mergedSoFar": [self.item_to_snapshot(i) for i in result]
            })

        while j < len(right):
            #drains the remaining elements from right
            chosen = right[j]
            j += 1
            result.append(chosen)

            #records each placement while draining (GUI)
            steps.append({
                "event": "place",
                "caption": f"Left half finished, placed remaining '{chosen.get_label()}' ({chosen.get_priority():.1f})",
                "comparing": None,
                "comparingItems": [],
                "placedLabel": chosen.get_label(),
                "mergedSoFar": [self.item_to_snapshot(i) for i in result]
            })

        return result, steps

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


#launch
demoGUI = GUI()