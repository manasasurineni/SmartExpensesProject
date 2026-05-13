import csv
import numpy as np
import pandas as pd

# 4
def total_spend_by_category():
	# print('Inprogress')
	try:
		df = pd.read_csv('user_expense_data.csv', low_memory=False)
		df.columns = df.columns.str.strip()

		
		# Access data by column name
		# print(df)

		df['Amount'] = pd.to_numeric(df['Amount'], errors='coerce')
		df['Amount'] = df['Amount'].fillna(0)

		category_totals = df.groupby('Category')['Amount'].sum().reset_index()
		print(category_totals)



	except FileNotFoundError:
		print('Error: The file \'user_expense_data.csv\' was not found.')

	except Exception as e:
		print('An unexpected error occurred: ', e)

# total_spend_by_category()