from apscheduler.schedulers.background import BackgroundScheduler
from apps.rrhh.task import task_basic

def init_scheduler():
    scheduler = BackgroundScheduler()
    scheduler.add_job(task_basic, 'interval', minutes=1)  # ejecuta cada minuto
    scheduler.start()