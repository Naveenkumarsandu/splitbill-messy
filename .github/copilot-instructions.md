Represent amounts as rupee strings with exactly two decimal places.
Split expenses equally in participant order, using whole rupees and assigning each leftover rupee to the next participant in that order.
POST /groups must return HTTP 201 with {id, name, participants}.
POST /groups/{id}/expenses must return HTTP 201; omitted participants means every group member in group order.
A missing group must return HTTP 404.
Bad amounts, unknown people, and empty names or participants must return HTTP 400 or 422, never HTTP 500.
