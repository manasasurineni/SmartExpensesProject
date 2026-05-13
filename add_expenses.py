import csv
import os
import sys

# 1 
def add_expenses(): 
	# print('Add in progress')
	# filename = input('Enter the name of file you want for expenses: ')
	filename = 'user_expense_data.csv'
	header=['Expense Name', 'Amount', 'Date', 'Category', 'Category Description']

	try:
		file_exists = os.path.isfile(filename)
		# print('file_exists: ', file_exists)
		with open(filename,'a', newline='') as file:
			# print('File Opened .....')
			writer = csv.writer(file)

			if not file_exists:
				writer.writerow(header)
				# print('writing header for first time')

			#For inputs 
			expense_name = input('Enter expense name: ')
			amount = int(input('Enter amount spent on expense: '))
			date = input('Enter date of expense in format (YYYY/MM/DD): ')
			category = input('Enter category of expense: ')
			category_description = input('Enter category description or notes: ')

			# print([expense_name, amount, date, category, category_description])
			#write a new row
			writer.writerow([expense_name, amount, date, category, category_description])
			# print('Values written')

	except PermissionError:
		print('Error: File is locked. Close the CSV.')
	except Exception as e:
		print('An unexpected error occurred: ', e)

	finally:
		file.close()
		# print('Inputs saved and stored into ', filename)
