class ClientService:
    def __init__(self, repo): self.repo=repo
    def create_client(self, name, phone, email=""):
        if not name.strip() or not phone.strip(): raise ValueError("ФИО и телефон обязательны")
        return self.repo.add(name.strip(),phone.strip(),email.strip())
