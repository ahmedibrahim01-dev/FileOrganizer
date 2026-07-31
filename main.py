import os 
import shutil
import json 
from datetime import datetime

def show_summary(counters):
    print("\n===== Summary =====")

    for folder, count in counters.items():

        print(f"{folder} : {count}")

def write_log(log,file,folder):
   
   time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
   log.write(f"{time} | {file} -------> {folder}\n")
 
def write_error(log,file,error):
   
   time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
   log.write(f"{time} | ERROR | {file} | {error}\n")
   
def process_file(source, destination , action ):
   
   if action == "move" : 
      
      shutil.move(source , destination)

   elif action == "copy" :
      
      shutil.copy(source, destination)

   else:

        raise ValueError("Invalid action")  
    
def get_folder(extension , types):
   
   return types.get(extension ,"Others")

def main():
   
    input_folder = input("Enter input folder: ").strip()

    output_folder = input("Enter output folder: ").strip()

    action = input("Choose action (move/copy): ").strip().lower()

    while action not in ["move", "copy"]:
       print("Invalid action")
       action = input("Choose action (move/copy): ").strip().lower()

    if not os.path.exists(input_folder):
      print("Folder does not exist")
      exit()

    files = os.listdir(input_folder)
    try :
        with open("config.json", "r") as config_file:
         types = json.load(config_file)

    except FileNotFoundError :
       print("config.json not found")
       return
      
    counters = {}

    for folder in types.values():

       counters[folder] = 0

    counters["Others"] = 0   
      
    with open ("organizer_log.txt" , "a") as log :

      for file in files : 
        if file.startswith("."):
          continue
  
        name , extension = os.path.splitext(file)

        folder = get_folder(extension , types)

        folder_path = os.path.join(output_folder,folder)

        destination = os.path.join(folder_path,file)

        source = os.path.join(input_folder, file)

        if os.path.exists(destination):
           print(f"{file} already exists")
           continue

        os.makedirs(folder_path, exist_ok=True)

        try :
        
         process_file(source,destination , action )
     
         counters[folder] += 1
  
         write_log(log,file,folder)
 
        except Exception as e :
           print(f"Error processing {file}: {e}")
           write_error(log,file,str(e))
       
    show_summary(counters)

main()




