"""
Simulation of the Newspaper Seller System
Notes: This is assignment #1 question 1 of COIS4470H.
Your Name: Mariam Merza

The newspaper seller buys newspapers at $0.33 each and sells them at $0.50 each.
Any unsold newspapers are sold for recycling at $0.05 each. If there is more demand than supply,
the seller incurs a lost profit of $0.17 for each unsatisfied demand.
The demand for newspapers depends on the type of day: good, fair, or poor.

Probabilities for day types:
- Good day: 0.35
- Fair day: 0.45
- Poor day: 0.20

Demand probabilities based on day type:
- Demand levels: [40, 50, 60, 70, 80, 90, 100]
- Good day demand: [0.03, 0.05, 0.15, 0.20, 0.35, 0.15, 0.07]
- Fair day demand: [0.10, 0.18, 0.40, 0.20, 0.08, 0.04, 0.00]
- Poor day demand: [0.44, 0.22, 0.16, 0.12, 0.06, 0.00, 0.00]   
"""

import random

random.seed(42) # for consistent results

DAY_TYPES = ["good", "fair", "poor"]
DAY_PROB = [0.35, 0.45, 0.20]
DEMAND_LEVELS = [40, 50, 60, 70, 80, 90, 100]
DEMAND_PROB = {
    "good": [0.03, 0.05, 0.15, 0.20, 0.35, 0.15, 0.07],
    "fair": [0.10, 0.18, 0.40, 0.20, 0.08, 0.04, 0.00],
    "poor": [0.44, 0.22, 0.16, 0.12, 0.06, 0.00, 0.00],
}

# function to build CDFs
def build_cdf(probabilities):
    # convert a probability list into a CDF
    cdf = [] # initialize empty CDF list
    total = 0.0 # running total
    for p in probabilities: # iterate through probabilities
        total += p  # add probabilities to running total
        cdf.append(total)   # append running total to CDF
    return cdf

# function to sample from a CDF
def sample_from_cdf(cdf):
    r = random.random() # generate random number between 0 and 1
    for i, value in enumerate(cdf): # iterate through CDF
        if r <= value:  # if random number is less than or equal to CDF value, return index
            return i
    return len(cdf) - 1 # return an index sampled from a CDF

# build all CDFs once
DAY_CDF = build_cdf(DAY_PROB) # build day type CDF
DEMAND_CDF = {day: build_cdf(probs) for day, probs in DEMAND_PROB.items()} # build demand CDFs for each day type

# simulation logic
# functions to get day type and demand
def get_day_type():
    index = sample_from_cdf(DAY_CDF)
    return DAY_TYPES[index]

def get_demand():
    day = get_day_type()
    demand_index = sample_from_cdf(DEMAND_CDF[day])
    return DEMAND_LEVELS[demand_index]

# calculate profit
def get_profit(demand, papers_bought):
    paper_cost = papers_bought * 0.33

    # if demand is greater than papers bought, calculate sales and lost profit
    if demand > papers_bought:
        sales = papers_bought * 0.50
        lost_profit = (demand - papers_bought) * 0.17
        return sales - paper_cost - lost_profit
    else:
        # if papers bought exceed demand, calculate sales and recycling
        sales = demand * 0.50
        recycled = (papers_bought - demand) * 0.05
        return sales - paper_cost + recycled

# run simulation for a given number of days and papers bought
def run_simulation(days, papers_bought):
    total_profit = 0.0
    for _ in range(days):
        demand = get_demand()
        total_profit += get_profit(demand, papers_bought)
    return total_profit / days

# run simulation for 1000, 10000 and 100000 days
SIM_DAYS = [1000, 10000, 100000]

for days in SIM_DAYS:
    print(f"\nSimulation length: {days} days") # print simulation length (number of days)

    results = [] # store results for each order quantity
    # run simulation for each order quantity
    for n in DEMAND_LEVELS:

        random.seed(42)
        
        avg_profit = run_simulation(days, n) # avergae profit will be computed here
        results.append((n, avg_profit)) # append order quantity and average profit to results

        # print number of newspapers and average profit
        print(f"Number of Newspapers = {n}, Average Profit = {avg_profit:.3f}")

    best_n, _ = max(results, key=lambda x: x[1]) # find order quantity with maximum average profit
    print(f"Optimal order quantity: {best_n}")  # print optimal order quantity (highest average profit)