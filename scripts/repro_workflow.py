import traceback
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.workflow.graph import create_loan_workflow

wf = create_loan_workflow()
session_id = wf.create_session('CUST001')
print('Session created:', session_id)

try:
    res = wf.process_message(session_id, 'Hi, I need a loan of 3 lakh rupees')
    print('Result:', res)
except Exception as e:
    print('Exception during workflow processing:')
    traceback.print_exc()
    raise
