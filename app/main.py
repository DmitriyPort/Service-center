from app.repositories.database import initialize
from app.repositories.request_repository import RequestRepository
from app.ui.console import run_menu
def main():
    initialize()
    run_menu(RequestRepository())
if __name__=="__main__": main()
