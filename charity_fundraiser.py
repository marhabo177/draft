def process_donations(pledge_list):
    cause_dict = {}
    for pledge in pledge_list:
        splitted_pledge = pledge.split(",")
        donor_name, cause, amount = splitted_pledge
        amount = int(amount)
        # cause_dict[cause] = [(donor_name, amount)]
        if cause in cause_dict:
            cause_dict[cause].append((donor_name, amount))
        else:
             cause_dict[cause]=[(donor_name, amount)]
    return cause_dict

def print_fund_totals(charity_dict):
    for key, val in charity_dict.items():
        sum=0
        for values in val:
            sum+= values[1]
        print(sum)

    # use second element for keys
    # rest for tuple



pledges = [
    "Alice,Animals,50",
    "Bob,Environment,100",
    "Charlie,Animals,25",
    "David,Education,200",
    "Eve,Environment,50",
    "Frank,Education,75"
]

charity_dict = process_donations(pledges)

print_fund_totals(charity_dict)