from src.tools.credit_tools import check_eligibility

if __name__ == '__main__':
    res = check_eligibility('CUST001', 400000)
    print(res)
