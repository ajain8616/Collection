import pandas as pd
sumOfQty=0
inventory = [
    {"style": "A", "composition" : [ 
        {"color" : "black" , "size": [{"size":"S" , "qty" : 10},
                                    {"size":"M" , "qty" : 19},
                                    {"size":"L" , "qty" : 25}]}
        ] }, 
    {"style": "B", "composition": [ 
        {"color" : "grey" , "size": [{"size":"S" , "qty" : 10},
                                    {"size":"M" , "qty" : 20},
                                    {"size":"L" , "qty" : 45},
                                    {"size":"xL" , "qty" : 25},
                                    {"size":"xxL" , "qty" : 60}]}
        ] },
  {"style": "C", "composition": [
      {"color" : "blue" , "size": [{"size":"S" , "qty" : 20},
                                    {"size":"xl" , "qty" :58},
                                    {"size":"xxL" , "qty" : 30}]},
        ] },
    {"style": "D", "composition":[ 
        {"color" : "white" , "size": [{"size":"S" , "qty" : 15},
                                    {"size":"M" , "qty" : 18},
                                    {"size":"L" , "qty" : 35},
                                    {"size":"xL" , "qty" : 45},
                                    {"size":"xxL" , "qty" : 55},
                                    ]}
        ]},
    {"style": "E", "composition":
        [ 
        {"color" : "green" , "size": [{"size":"S" , "qty" : 20},
                                    {"size":"M" , "qty" : 17},
                                    {"size":"L" , "qty" : 65}]}
        ]}
]
# browse through the inventory and print how many items are there against a specific style
def colorSize():  
    #  print('Style:',item["style"],'\nComposition:',item["composition"])
     print()      
for item in inventory:
 for newItem in item["composition"]:
    #    print('Colors:',newItem["color"],'\nSize:',newItem["size"]) 
       for newItems in newItem["size"]:
        # print('Sizes:',newItems["size"],'\nQTY:',newItems["qty"]) 
        sumOfQty=sumOfQty+newItems["qty"]
         print('Total Sum is:',sumOfQty)
colorSize()
        