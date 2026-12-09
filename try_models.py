from desk.models import Complaint

good = Complaint(
    complaint_id="C101", customer_id="SB1001", channel="app", text="Please block my card now. Plzzzzz"
)

print(good)

bad = Complaint(
    complaint_id="C101", customer_id="S1001", channel="wow", text="Helppp"
)

print(bad)