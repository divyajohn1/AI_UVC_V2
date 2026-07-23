from app.controller.state_machine import StateMachine


def run_uvc_disinfection_system():
    machine = StateMachine(countdown_duration=3)
    machine.run_cycle()


def main():
    run_uvc_disinfection_system()


if __name__ == "__main__":
    main()
