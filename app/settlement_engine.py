from app.currency_utils import as_money, round_rupees


def balances_for(expenses, members):
    balances = {member: 0.0 for member in members}
    for expense in expenses:
        amount = round_rupees(expense["amount"])
        participants = expense["participants"] or list(members)
        whole_rupees = int(amount)
        base_share, remainder = divmod(whole_rupees, len(participants))
        shares = {
            person: base_share + (index < remainder)
            for index, person in enumerate(participants)
        }
        fractional = round(amount - whole_rupees, 2)
        balances[expense["payer"]] = round(balances[expense["payer"]] + amount, 2)
        for index, person in enumerate(participants):
            share = shares[person] + (fractional if index == len(participants) - 1 else 0)
            balances[person] = round(balances[person] - share, 2)
    return balances


def settle(expenses, members):
    balances = balances_for(expenses, members)
    debtors = sorted(
        ((round(-amount, 2), name) for name, amount in balances.items() if amount < -0.001)
    )
    creditors = sorted(
        ((round(amount, 2), name) for name, amount in balances.items() if amount > 0.001)
    )
    transfers = []
    i = 0
    j = 0
    while i < len(debtors) and j < len(creditors):
        owed, debtor = debtors[i]
        due, creditor = creditors[j]
        paid = round(min(owed, due), 2)
        rendered = as_money(paid)
        if not isinstance(rendered, str):
            rendered = f"{rendered:.2f}"
        transfers.append({"from": debtor, "to": creditor, "amount": rendered})
        owed = round(owed - paid, 2)
        due = round(due - paid, 2)
        debtors[i] = (owed, debtor)
        creditors[j] = (due, creditor)
        if owed <= 0:
            i += 1
        if due <= 0:
            j += 1
    return transfers
