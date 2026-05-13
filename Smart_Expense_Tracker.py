import csv
from add_expenses import add_expenses
from view_expenses import view_expenses
from total_spending import total_spending
from total_spend_by_category import total_spend_by_category

def main():
	print('Options to Track your Expenses: \n1. Add Expense \n2. View Expenses \n3. View Total Spending \n4. View Spending by Category \n5. Exit \n0. To see Menu Options')
	# opt=int(input('Select you option to proceed further: '))

	while True:
		try:
			opt=int(input('Select you option to proceed further: '))

		# except Exception as e:
			# return f"An unexpected error occurred: {e}"
		except :
			print('Please enter a Valid number from Menu options or Enter 0 to see Menu options')

		else:
			if (opt==5):
				print('Exiting the Expense Tracker')
				break
				
			elif (opt==1):
				add_expenses()
				# break

			elif (opt ==2):
				view_expenses()
				# break

			elif (opt ==3):
				total_spending()

			elif (opt ==4):
				total_spend_by_category()

			elif (opt==0):
				print('Options to Track your Expenses: \n1. Add Expense \n2. View Expenses \n3. View Total Spending \n4. View Spending by Category \n5. Exit')

			else:
				print('Please select a valid option or Enter 0 to see Menu Options')




if __name__ == "__main__":
    main()