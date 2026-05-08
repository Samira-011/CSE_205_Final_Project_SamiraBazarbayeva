class Item:
 def __init__(self,item_id ,name, category, location_found, status):
     self.item_id= item_id
     self.name = name
     self.category= category
     self.location_found= location_found
     self.status= status
     
def to_dict(self):
    return{
     " item_id": self.item_id,
     "name": self.name,
     "category": self.category,
     "location_found": self.location,
     "status": self.status,
       }

def load_items():
    try:
        with open(File_name,"r") as file:
         data = json.load(file)
        return data
        except FileNotFoundError:
            return[]
        
def save_items(items):
    with open (File_name, "w") as file:
        json.dump(items, file, indent = 4)
        
        
def add_item(items):
    item_id = input("enter item ID: ")
    name = input(" enter item name: ")
    category = input("enter category of item: ")
    location_found = input("enter location: ")
    
  def  item = LostItem(item_id, name, category , location )
    items.append(item, to_dict())
    
    save_items(items)
     print("item added successfully")
     
     
def view_items(items):
    if not items:
        print("no items found")
    else:
        for item in items:
            print (item)
            
def search_item(items):
    keyword = input("enter item name or category: ").lower()
    found= False
    for item in items:
        if keyword in item [ "name"].lower():
            or keyword in item [ :category].lower():
                print(item)
                found = True
        if not found:
            print("item not found")
                
            
def mark_claimed(items):
    item_id = input("enter item ID to mark claimed: ")
    for item in items:
        if item["item_id"] == item_id:
            item["status"] = "claimed"
            save_items(items)
            print("Item marked as claimed")
            return
        print("item noy found")
        
def delete_items(items):
    item_id = input("enter item id to delete: ")
    for item in items:
        if item["item_id"]== item_id:
            items.remove(item)
            save items(items)
            print ("item deleted")
            return
        print("item not deleted")
        
def menu():
    items = load_items()
    while True:
        print("\n---  Lost and found system ---)")
print("1. add lost item")
print("2. view all items")
print("3. mark as claimed")
print(" delete item")                
print("6. exit")

choice = input( "enter your choice")              

if choice == "1":
    add_item(items)


elif choice == "2":
view_item(items)

elif choice == "3":
search_item(items)

elif choice == "4":
mark_claimed(items)

elif choice == "5":                
delete_item(items)

elif choice == "6":
print ("goodbye")
break 

else:
    print("invalid choice. try again")
    
   menu() 
    

def sort_categories(items):
    sorted_items = sorted(items , key = lambda x: x["category"])
    print("items sorted by categories")
    for item in sorted_items:
        print(item)
                
                
                
                
                
                
                
                
                
                
                