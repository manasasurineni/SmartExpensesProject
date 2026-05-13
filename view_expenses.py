import csv
import numpy as np
import pandas as pd
# 2
def view_expenses():
	# print('View in progress')
	try:
		df = pd.read_csv('user_expense_data.csv', low_memory=False)
		df.columns = df.columns.str.strip()
		# print(df.head())
		
		# Access data by column name
		print(df)


	except FileNotFoundError:
		print('Error: The file \'user_expense_data.csv\' was not found.')

	except Exception as e:
		print('An unexpected error occurred: ', e)




# view_expenses()
