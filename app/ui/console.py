def run_menu(repository):
    while True:
        print("\\nСервисный центр: 1 — заявки, 0 — выход")
        choice=input("> ").strip()
        if choice=="0": break
        if choice=="1":
            for r in repository.list_all(): print(f"#{r['id']} | {r['equipment']} | {r['status']}")
