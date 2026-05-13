import csv
import numpy as np
import pandas as pd

# 3
def total_spending():
	# print('Total Spending')
	try:
		df = pd.read_csv('user_expense_data.csv', low_memory=False)
		df.columns = df.columns.str.strip()

		# Access data by column name
		# print(df)

		df['Amount'] = pd.to_numeric(df['Amount'], errors='coerce')
		df['Amount'] = df['Amount'].fillna(0)

		total_spending = df['Amount'].sum()
		print(f'total_spending : ${total_spending}')

	except FileNotFoundError:
		print('Error: The file \'user_expense_data.csv\' was not found.')

	except Exception as e:
		print('An unexpected error occurred: ', e)

# total_spending()