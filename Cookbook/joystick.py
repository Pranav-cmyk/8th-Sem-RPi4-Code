from inputs import get_gamepad


def main():
    while True:
        events = get_gamepad()
        for event in events:
            if event.ev_type in ["Sync", "Misc"]:
                continue
            print(event.ev_type, event.code, event.state)


if __name__ == "__main__":
    main()
