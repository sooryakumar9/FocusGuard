from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.jobstores.sqlalchemy import SQLAlchemyJobStore
import logging
from typing import Callable
from datetime import datetime

class SchedulerManager:
    def __init__(self, db_url: str = "sqlite:///exam_focus.db"):
        self.scheduler = BackgroundScheduler()
        # Persist jobs in the same SQLite DB
        self.scheduler.add_jobstore(SQLAlchemyJobStore(url=db_url), 'default')
        self.scheduler.start()
        logging.info("Scheduler started.")

    def add_one_time_job(self, func: Callable, run_date: datetime, *args):
        try:
            job = self.scheduler.add_job(func, 'date', run_date=run_date, args=args)
            return job.id
        except Exception as e:
            logging.error(f"Failed to add one-time job: {e}")
            return None

    def add_recurring_job(self, func: Callable, hour: int, minute: int, days_of_week: str, *args):
        """
        days_of_week: 'mon-fri', 'mon,wed,fri', etc.
        """
        try:
            job = self.scheduler.add_job(
                func, 
                'cron', 
                day_of_week=days_of_week, 
                hour=hour, 
                minute=minute, 
                args=args
            )
            return job.id
        except Exception as e:
            logging.error(f"Failed to add recurring job: {e}")
            return None

    def stop(self):
        self.scheduler.shutdown()
