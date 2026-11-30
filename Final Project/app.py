import gradio as gr

class Item:
    def __init__(self, label, weight, fragility):
        #upon creation of each object, a constant private label, weight, and fragility is set
        self.__LABEL = label
        self.__WEIGHT = weight
        self.__FRAGILITY = fragility

    def get_label(self):
        #gets the label of the item
        return self.__LABEL

    def get_weight(self):
        #gets the weight of the item
        return self.__WEIGHT

    def get_fragility(self):
        #gets the fragility of the item
        return self.__FRAGILITY

class ItemHandler:
    def __init__(self):
        #upon creation of object, an empty list is created to represent the list of items
        self.__items = []

    def add_item(self, item):
        #adds a given item to the list of items
        self.__items.append(item)

    def get_items(self):
        #gets the list of items
        return self.__items