import gradio as gr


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
    def __init__(self, maxWeight, packing):
        #upon creation of object, an empty list is created to represent the list of items and sorted items
        #A maxWeight variable is also created to represent the max weight someone can carry
        #A packing variable is also created to represent whether they are packing or unpacking
        self.__items = []
        self.__sortedItems = []
        self.__maxWeight = maxWeight
        self.__packing = packing

    def add_item(self, item):
        #adds a given item to the list of items
        self.__items.append(item)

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

    def merge_sort(self, arr):
        length = len(arr)
        if length <= 1:
            #base case
            return arr

        mid = length//2
        #splits the array in half
        left = self.merge_sort(arr[:mid])
        right = self.merge_sort(arr[mid:])

        return self.merge(left, right)


    def merge(self, left, right):
        result = []
        #new array is created
        i = j = 0
        while i < len(left) and j < len(right):
        # goes through elems in left and right
            leftScore = left[i].get_priority()
            rightScore = right[j].get_priority()
            #gets the priority scores for the current elements
            if self.__packing:
            #changes whether sorting in ascending or descending depending on packing
                if (leftScore <= rightScore):
                    result.append(left[i])
                    i += 1
                else:
                    result.append(right[j])
                    j += 1
            else:
                if (leftScore >= rightScore):
                    result.append(left[i])
                    i += 1
                else:
                    result.append(right[j])
                    j += 1

        result.extend(left[i:])
        result.extend(right[j:])

        self.__sortedItems = result
        return result

    def get_items(self):
        #gets the list of items
        return self.__items

    def set_packing(self, packing):
        #set whether packing(true) or unpacking(false)
        self.__packing = packing

    def get_sortedItems(self):
        #get the list of sorted items
        return self.__sortedItems
