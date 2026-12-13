def _amount_cents(amount):
    rupees, paise = amount.split(".")
    return int(rupees) * 100 + int(paise)


def _balances_in_cents(expenses, members):
    balances = {member: 0 for member in members}
    for expense in expenses:
        amount = _amount_cents(expense["amount"])
        participants = expense["participants"] or list(members)
        whole_rupees, paise = divmod(amount, 100)
        base_rupees, extra_rupees = divmod(whole_rupees, len(participants))
        base_paise, extra_paise = divmod(paise, len(participants))
        balances[expense["payer"]] += amount
        for index, person in enumerate(participants):
            share = 100 * (base_rupees + (index < extra_rupees))
            share += base_paise + (index < extra_paise)
            balances[person] -= share
    return balances


def balances_for(expenses, members):
    return {member: amount / 100 for member, amount in _balances_in_cents(expenses, members).items()}


def settle(expenses, members):
    balances = _balances_in_cents(expenses, members)
    debtors = sorted(
        ((-amount, name) for name, amount in balances.items() if amount < 0)
    )
    creditors = sorted(
        ((amount, name) for name, amount in balances.items() if amount > 0)
    )
    transfers = []
    i = 0
    j = 0
    while i < len(debtors) and j < len(creditors):
        owed, debtor = debtors[i]
        due, creditor = creditors[j]
        paid = min(owed, due)
        rendered = f"{paid // 100}.{paid % 100:02d}"
        transfers.append({"from": debtor, "to": creditor, "amount": rendered})
        owed -= paid
        due -= paid
        debtors[i] = (owed, debtor)
        creditors[j] = (due, creditor)
        if owed == 0:
            i += 1
        if due == 0:
            j += 1
    return transfers
