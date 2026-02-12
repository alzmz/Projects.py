# -------------------------------------------------------
# Bag of Coins Program
# Name: Alex Etetafia Jr
# Date: 02/10/2026
#
# This program takes a list of coin diameters and counts
# how many of each coin type is in the bag. It also totals
# the value of only US coins. Foreign coins are counted but
# not added to the total value.
# -------------------------------------------------------

# coin size constants in mm
QUARTER = 24
DIME = 18
NICKEL = 21
PENNY = 19


# -------------------------------------------------------
# tally_coin()
# goes through the bag list and counts each coin
# returns counts in this order:
# quarter, dime, nickel, penny, foreign
# -------------------------------------------------------
def tally_coin(bag):
    q = 0
    d = 0
    n = 0
    p = 0
    f = 0

    for coin in bag:
        if coin == QUARTER:
            q += 1
        elif coin == DIME:
            d += 1
        elif coin == NICKEL:
            n += 1
        elif coin == PENNY:
            p += 1
        else:
            f += 1

    return q, d, n, p, f


# -------------------------------------------------------
# calculate_bag_value()
# adds up the value of US coins only
# -------------------------------------------------------
def calculate_bag_value(q, d, n, p):
    total = 0.0
    total += q * 0.25
    total += d * 0.10
    total += n * 0.05
    total += p * 0.01
    return total


# -------------------------------------------------------
# display_coin_count()
# prints the number of each type of coin
# -------------------------------------------------------
def display_coin_count(q, d, n, p, f):
    print("The bag contains the following coins:")
    print("Quarter:", q)
    print("Dime:", d)
    print("Nickel:", n)
    print("Penny:", p)
    print("Foreign:", f)


# -------------------------------------------------------
# main()
# creates the bag, calls the functions, prints results
# -------------------------------------------------------
def main():
    bag_coin = [24,32,21,18,21,24,18,24,25,18,24,18,23,21,19,24,19,20,19,20,21,19]

    q, d, n, p, f = tally_coin(bag_coin)

    display_coin_count(q, d, n, p, f)

    value = calculate_bag_value(q, d, n, p)

    print("Total value in the bag: $%.2f" % value)


# and run the program
main()
