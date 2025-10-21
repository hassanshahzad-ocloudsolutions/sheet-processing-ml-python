import openpyxl as opx
from openpyxl.chart import BarChart, Reference

'''Automation with python, in some spreadsheet say we have 1 Billion records and 10 columns, let say we have to calculate
11th coloum value for each 1 Billion records using 1,2,3,4 columns putting them in formula and get result, but we can automate this
process using python script'''


def openpyxl_basics(filename):
    wb = opx.load_workbook(filename) #can have multiple sheets
    sheet = wb['Sheet1'] #accessing first sheet of out workbook
    cell = sheet['a1'] #acessing first cell of our sheet1
    cell2 = sheet.cell(2,1) # second row and first colum
    print(cell.value) #transaction_id as it is present in 1st row and 1st column
    print(cell2.value)
    print(sheet.max_row)
    print(sheet.max_column)
    print("\n")

def adding_column(filename):
    wb = opx.load_workbook(filename) #can have multiple sheets
    sheet = wb['Sheet1']
    #getting price coloum values and showing price after 10% discount
    for row in range(2,sheet.max_row+1):
        cell = sheet.cell(row,3)
        after_discount_price = cell.value - (cell.value*0.10)
        after_discount_cell = sheet.cell(row,4)
        after_discount_cell.value = after_discount_price
    wb.save('./data/transactions2.xlsx')

def chart(filename):
    wb = opx.load_workbook(filename)
    sheet = wb['Sheet1']
    values = Reference(sheet, min_row=2 ,max_row=sheet.max_row, min_col=4, max_col=4)
    chart = BarChart()
    chart.add_data(values)
    sheet.add_chart(chart, 'e2')
    wb.save('./data/transactions2.xlsx')


 
openpyxl_basics("./data/transactions.xlsx")
adding_column("./data/transactions.xlsx")
chart("./data/transactions2.xlsx")