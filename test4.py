import pandas as pd
import os
print(os.getcwd())

class Opexcel():
    def __init__(self,file_name):
        self.file_name = file_name
        self.df = None
        try:
            self.df = pd.read_excel(self.file_name)
        except FileNotFoundError as e:
            print(f'提示：文件{self.file_name}不存在')
        

    def get_data(self):
        return self.df

if __name__ == '__main__':
    op_excel = Opexcel('else/test.xlsx')
    if op_excel.get_data() is not None:
        print(op_excel.get_data())
    else:
        print("未读取到Excel数据，请检查文件是否存在")