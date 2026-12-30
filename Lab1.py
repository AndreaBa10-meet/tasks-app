import flet as ft
from dataclasses import dataclass

@dataclass
class Task:
    title: str = ""
    due_day: str = ""
    priority: int = 1
    done: bool = False

    def describe(self):
        status = "[ X ]" if self.done else "[    ]"
        return f"{status} (Due Day: {self.due_day}) {self.title} (Priority: {self.priority})"
    
    def complete(self):
        self.done = True

    def is_urgent(self):
        return self.due_day.lower() == "sunday"


task_1 = Task("Finish DEV Lab 1","Sunday", 1, False)
task_2 = Task("Research Feasibilty","Next Sunday", 3, False)
task_3 = Task("Outline App Features","Next Sunday", 2, False)

@ft.control
class TaskCard(ft.Container):
    title: str = ""
    due_day: str = ""
    priority: int = 1
    done: bool = False

    def init(self):
        self.content = ft.Column(controls=[
            ft.Text(self.title, weight=ft.FontWeight.BOLD, size = 20),
            ft.Text(self.due_day, size=12),
            ft.Text(f"Priority: {str(self.priority)}", weight=ft.FontWeight.BOLD, size=12),
        ])
        self.padding = 30
        self.bgcolor = ft.Colors.GREY_100
        self.width = 350
        self.height = 150




def main(page: ft.Page):
    page.add(ft.Text("My DEV Tasks", size=20, weight= "bold"))
    
    tasks = [task_1, task_2, task_3]

    task_2.complete()
    task_1.is_urgent()

    task_cards = [
    TaskCard(
        title=task.title,
        due_day=task.due_day,
        priority=task.priority,
        done=task.done
    )
    for task in tasks
    ]
    page.add(*task_cards)

    for task, card in zip(tasks, task_cards):
        if task.done:
            card.bgcolor = "green"

        elif task.is_urgent():
            card.bgcolor = "red"

    page.update()

ft.run(main)