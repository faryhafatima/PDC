"""Sending a Celery task: the main program asks a worker to do the job in the background.
Real-world use: a shop website sends a job to the queue and continues without waiting.
Run AFTER the worker is running:
    python Chapter6/05_celery_add_main.py
(The answer appears in the worker window, not here.)
"""
import add_task

if __name__ == "__main__":
    result = add_task.add.delay(5, 5)
    print("Task sent to the worker. Check the worker window for the answer (10).")
