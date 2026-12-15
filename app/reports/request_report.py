import csv
def export_requests(rows, path):
    fields=list(rows[0]) if rows else ["id","client_id","equipment","problem","status","created_at"]
    with open(path,"w",newline="",encoding="utf-8-sig") as f:
        writer=csv.DictWriter(f,fieldnames=fields); writer.writeheader(); writer.writerows(rows)
