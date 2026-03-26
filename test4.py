import pandas as pd
import os
print(os.getcwd())

class op_excel():
    def __init__(self,file_name):
        self.file_name = file_name
        self.df = pd.read_excel(self.file_name)

    def get_data(self):
        return self.df

if __name__ == '__main__':
    op_excel = op_excel('else/test.xlsx')
    print(op_excel.get_data())