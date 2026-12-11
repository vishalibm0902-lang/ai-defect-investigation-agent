import json
import sys

class FileLoader:

   def __init__(self):
      pass

   def load_defects(self,file_path):
         try:
          with open(file_path,"r", encoding="utf-8") as file:
           data = json.load(file)
          if data is None:
             raise FileNotFoundError()
          else:
           return data
         except FileNotFoundError as e:
           print(f"Defect json file not found: {e}",file=sys.stderr)
          
       
   def extract_error_logs(self, logs):
      """Return only the lines of the log file whose level is ERROR."""
      with open(logs, encoding="utf-8") as f:
         return [line for line in f if " ERROR " in line]
             
   