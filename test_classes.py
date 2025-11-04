def main():
    #The Todo class
    from todo import Todo
    todo = Todo()
    todo.addTask("Make the bed")
    todo.addTask("Do homework")
    todo.addTask("Check email")
    print(repr(todo))
    #The SchoolTasks class
    from schooltasks import SchoolTasks
    school = SchoolTasks()
    school.addTask("11/20/2025","Take english test")
    school.addTask("11/15/2025","Do math assignment")
    school.addTask("11/07/2025","Complete online programming quiz")
    print(repr(school))
    print(school)
    #The TaskTracker class
    from tasktracker import TaskTracker
    tracker = TaskTracker("Home Tasks")
    tracker.addTask("11/20/2025","Walk the dog")
    tracker.addTask("11/15/2025","Go to appointment")
    tracker.addTask("11/07/2025","Visit neighbors", "11/01/2025")
    tracker.addTask("11/18/2025", "Go to work", "11/02/2025")
    print(repr(tracker))
    tracker.removeTask("Visit neighbors")
    print(repr(tracker))
    print(str(tracker))

    #call generate list
    generate_list(todo)
    generate_list(school)
    generate_list(tracker)


def generate_list(t) :
    from todo import Todo
    if not  isinstance(t, Todo) :
        print("Not Todo Class")
        return NotImplemented
    print("Generate List Function")
    print(t)

main()    