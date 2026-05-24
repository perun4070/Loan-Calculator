import math
import argparse

parser = argparse.ArgumentParser()
parser.add_argument('--payment')
parser.add_argument('--principal')
parser.add_argument('--periods')
parser.add_argument('--interest')
parser.add_argument('--type')

n_para = 0
is_plus = 0

args = parser.parse_args()
if args.payment:
    n_para += 1
    payment = float(args.payment)
    is_plus += payment > 0
if args.principal:
    n_para += 1
    principal = float(args.principal)
    is_plus += principal > 0
if args.periods:
    n_para += 1
    periods = float(args.periods)
    is_plus += periods > 0
if args.interest:
    n_para += 1
    interest = float(args.interest)/(12 * 100)
    is_plus += interest > 0

can_solve = not(args.type == 'diff' and (args.payment)) and args.interest and is_plus and n_para == is_plus

if n_para > 2 and args.type in ['annuity', 'diff'] and can_solve:
    if not args.payment:
        if args.type == 'annuity':
            payment = principal * interest * math.pow(1 + interest, periods)/(math.pow(1 + interest, periods) - 1)
            payment = math.ceil(payment)
            print(f'Your monthly payment = {payment}!')
        if args.type == 'diff':
            p_sum = 0
            periods = int(periods)
            for month in range(1, periods+1):
                month = month
                payment = (principal / periods) + interest * (principal - (principal * (month - 1))/periods)
                payment = math.ceil(payment)
                p_sum += payment
                print(f'Month {month}: payment is {payment}')
            overpayment = math.ceil(p_sum - principal)
            print(f'\nOverpayment = {overpayment}')
    if not args.principal:
        principal = payment/(interest * math.pow(1 + interest, periods)/(math.pow(1 + interest, periods) - 1))
        print(f'Your monthly principal = {principal}!')
    if not args.periods:
        periods = math.log(payment / (payment - interest * principal),1 + interest)
        periods = math.ceil(periods)
        years = periods // 12
        months = math.ceil(periods % 12)
        if years and months:
            print(f'It will take {years} years and {months} months to repay this loan!')
        if years and not months:
            print(f'It will take {years} years to repay this loan!')
        if months and not years:
            print(f'It will take {months} months to repay this loan!')
        overpayment = principal - periods * payment
        print(f'Overpayment = {overpayment}')
else:
    print('Incorrect parameters')

