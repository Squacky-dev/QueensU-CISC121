import gradio as gr

class Item:
    def __init__(self, label, weight, fragility):
        #upon creation of each object, a private label, weight, and fragility is set
        self.__label = label
        self.__weight = weight
        self.__fragility = fragility

    def get_label(self):
        #gets the label of the item
        return self.__label

    def get_weight(self):
        #gets the weight of the item
        return self.__weight

    def get_fragility(self):
        #gets the fragility of the item
        return self.__fragility