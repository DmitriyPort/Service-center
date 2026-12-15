from datetime import datetime
STATUSES={"Новая","В диагностике","Ожидает запчасти","В ремонте","Готова","Выдана","Отменена"}
class RequestService:
    def __init__(self, repo, clients): self.repo,self.clients=repo,clients
    def create_request(self, client_id, equipment, problem):
        if not self.clients.get(client_id): raise ValueError("Клиент не найден")
        if not equipment.strip() or not problem.strip(): raise ValueError("Укажите технику и неисправность")
        return self.repo.add(client_id,equipment.strip(),problem.strip(),datetime.now().isoformat(timespec="seconds"))
    def change_status(self, request_id, status):
        if status not in STATUSES: raise ValueError("Недопустимый статус")
        if not self.repo.set_status(request_id,status): raise ValueError("Заявка не найдена")
