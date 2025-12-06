# tests/test_calculations.py
def test_calculation_crud(client):
    # register and login
    payload = {"username": "calcuser", "email": "calc@example.com", "password": "pass1234"}
    r = client.post("/users/register", json=payload)
    assert r.status_code == 201

    login_payload = {"username": "calcuser", "email": "calc@example.com", "password": "pass1234"}
    r2 = client.post("/users/login", json=login_payload)
    token = r2.json()["access_token"]
    auth = {"Authorization": f"Bearer {token}"}

    # create calculation
    calc_payload = {"title": "Add", "expression": "2+2"}
    r3 = client.post("/calculations/", json=calc_payload, headers=auth)
    assert r3.status_code == 201
    calc = r3.json()
    calc_id = calc["id"]

    # read
    r4 = client.get(f"/calculations/{calc_id}")
    assert r4.status_code == 200
    assert r4.json()["title"] == "Add"

    # update
    update_payload = {"title": "Add updated", "expression": "3+4"}
    r5 = client.put(f"/calculations/{calc_id}", json=update_payload, headers=auth)
    assert r5.status_code == 200
    assert r5.json()["title"] == "Add updated"

    # delete
    r6 = client.delete(f"/calculations/{calc_id}", headers=auth)
    assert r6.status_code == 204

    # ensure gone
    r7 = client.get(f"/calculations/{calc_id}")
    assert r7.status_code == 404
