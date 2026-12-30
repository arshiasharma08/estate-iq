def mortgage_payment(price, down_payment, interest_rate, years):
    if price <= 0:
        raise ValueError("Property price must be positive.")

    if down_payment < 0 or down_payment > price:
        raise ValueError("Invalid down payment.")

    if interest_rate < 0:
        raise ValueError("Interest rate cannot be negative.")

    if years <= 0:
        raise ValueError("Loan term must be positive.")

    loan = price - down_payment
    monthly_rate = interest_rate / 100 / 12
    months = years * 12

    if monthly_rate == 0:
        return loan / months

    return loan * (
        monthly_rate * (1 + monthly_rate) ** months
    ) / (
        (1 + monthly_rate) ** months - 1
    )


def calculate_effective_rent(monthly_rent, vacancy_rate):
    if monthly_rent < 0:
        raise ValueError("Rent cannot be negative.")

    if vacancy_rate < 0 or vacancy_rate > 100:
        raise ValueError("Vacancy rate must be between 0 and 100.")

    return monthly_rent * (1 - vacancy_rate / 100)


def calculate_noi(monthly_rent, monthly_expenses):
    if monthly_rent < 0 or monthly_expenses < 0:
        raise ValueError("Rent and expenses cannot be negative.")

    return (monthly_rent - monthly_expenses) * 12


def calculate_cap_rate(noi, price):
    if price <= 0:
        raise ValueError("Property price must be positive.")

    return (noi / price) * 100


def calculate_cash_flow(noi, monthly_mortgage):
    if monthly_mortgage < 0:
        raise ValueError("Mortgage cannot be negative.")

    return noi - monthly_mortgage * 12


def calculate_cash_on_cash(annual_cash_flow, cash_invested):
    if cash_invested <= 0:
        raise ValueError("Cash invested must be positive.")

    return (annual_cash_flow / cash_invested) * 100


def calculate_roi(net_profit, total_investment):
    if total_investment <= 0:
        raise ValueError("Total investment must be positive.")

    return (net_profit / total_investment) * 100


def calculate_future_value(price, appreciation_rate, years):
    if price <= 0:
        raise ValueError("Property price must be positive.")

    if appreciation_rate < -100:
        raise ValueError("Invalid appreciation rate.")

    if years < 0:
        raise ValueError("Years cannot be negative.")

    return price * (1 + appreciation_rate / 100) ** years


def calculate_future_value(price, appreciation_rate, years):
    if price <= 0:
        raise ValueError("Property price must be positive.")

    if appreciation_rate < -100:
        raise ValueError("Invalid appreciation rate.")

    if years < 0:
        raise ValueError("Years cannot be negative.")

    return price * (1 + appreciation_rate / 100) ** years


def remaining_mortgage_balance(price, down_payment,
                               interest_rate, years, years_paid):
    payment = mortgage_payment(
        price, down_payment, interest_rate, years
    )

    if years_paid < 0 or years_paid > years:
        raise ValueError("Invalid number of years paid.")

    loan = price - down_payment
    monthly_rate = interest_rate / 100 / 12
    payments_made = years_paid * 12

    if monthly_rate == 0:
        return max(0, loan - payment * payments_made)

    balance = (
        loan * (1 + monthly_rate) ** payments_made
        - payment * (
            ((1 + monthly_rate) ** payments_made - 1)
            / monthly_rate
        )
    )

    return max(0, balance)


def calculate_investment_profit(
    price, down_payment, interest_rate, years,
    monthly_rent, monthly_expenses, vacancy_rate,
    closing_costs, appreciation_rate, holding_period,
    selling_cost_rate
):
    if holding_period <= 0:
        raise ValueError("Holding period must be positive.")

    if selling_cost_rate < 0 or selling_cost_rate > 100:
        raise ValueError("Invalid selling cost rate.")

    if closing_costs < 0:
        raise ValueError("Closing costs cannot be negative.")

    mortgage = mortgage_payment(
        price, down_payment, interest_rate, years
    )

    effective_rent = calculate_effective_rent(
        monthly_rent, vacancy_rate
    )

    noi = calculate_noi(effective_rent, monthly_expenses)

    annual_cash_flow = calculate_cash_flow(noi, mortgage)

    future_value = calculate_future_value(
        price, appreciation_rate, holding_period
    )

    remaining_balance = remaining_mortgage_balance(
        price, down_payment, interest_rate, years,
        min(holding_period, years)
    )

    selling_costs = future_value * selling_cost_rate / 100

    equity = future_value - remaining_balance

    sale_proceeds = equity - selling_costs

    total_cash_flow = (
        noi * holding_period
        - mortgage * 12 * min(holding_period, years)
    )

    initial_investment = down_payment + closing_costs

    net_profit = (
        sale_proceeds + total_cash_flow - initial_investment
    )

    roi = calculate_roi(net_profit, initial_investment)

    return {
        "Future Property Value": future_value,
        "Remaining Mortgage": remaining_balance,
        "Property Equity": equity,
        "Selling Costs": selling_costs,
        "Net Sale Proceeds": sale_proceeds,
        "Annual Cash Flow While Financed": annual_cash_flow,
        "Total Rental Cash Flow": total_cash_flow,
        "Initial Investment": initial_investment,
        "Net Profit": net_profit,
        "ROI (%)": roi
    }


if __name__ == "__main__":
    price = 500000
    down_payment = 100000
    interest_rate = 6.5
    years = 30
    monthly_rent = 4000
    monthly_expenses = 1000
    closing_costs = 10000
    vacancy_rate = 5

    mortgage = mortgage_payment(
        price, down_payment, interest_rate, years
    )

    effective_rent = calculate_effective_rent(
        monthly_rent, vacancy_rate
    )

    noi = calculate_noi(effective_rent, monthly_expenses)

    cap_rate = calculate_cap_rate(noi, price)

    annual_cash_flow = calculate_cash_flow(noi, mortgage)

    monthly_cash_flow = annual_cash_flow / 12

    cash_invested = down_payment + closing_costs

    cash_on_cash = calculate_cash_on_cash(
        annual_cash_flow, cash_invested
    )

    print("EstateIQ Investment Analysis")
    print(f"Property Price: ${price:,.2f}")
    print(f"Monthly Rent: ${monthly_rent:,.2f}")
    print(f"Vacancy Rate: {vacancy_rate:.2f}%")
    print(f"Effective Monthly Rent: ${effective_rent:,.2f}")
    print(f"Monthly Mortgage: ${mortgage:,.2f}")
    print(f"Annual NOI: ${noi:,.2f}")
    print(f"Cap Rate: {cap_rate:.2f}%")
    print(f"Monthly Cash Flow: ${monthly_cash_flow:,.2f}")
    print(f"Annual Cash Flow: ${annual_cash_flow:,.2f}")
    print(f"Cash-on-Cash Return: {cash_on_cash:.2f}%")

    results = calculate_investment_profit(
        price=price,
        down_payment=down_payment,
        interest_rate=interest_rate,
        years=years,
        monthly_rent=monthly_rent,
        monthly_expenses=monthly_expenses,
        vacancy_rate=vacancy_rate,
        closing_costs=closing_costs,
        appreciation_rate=3,
        holding_period=10,
        selling_cost_rate=6
    )

    print("\nLong-Term Investment Analysis")

    for key, value in results.items():
        if key == "ROI (%)":
            print(f"{key}: {value:.2f}%")
        else:
            print(f"{key}: ${value:,.2f}")
