#读取yaml文件，实行数据分离
import yaml
import os

def get_account_data():
       file_path = os.path.join(r"E:\project_bqg",r"E:\project_bqg\config\account.yaml")
       with open(file_path,"r",encoding="utf-8")as f:
              data = yaml.safe_load(f)
       return data




