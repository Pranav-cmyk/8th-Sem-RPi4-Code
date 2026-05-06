from inputs import get_gamepad

from .settings import ACTION_MAP


class Joystick:
    def __init__(self):
        self.events = None

    def update(self):
        try:
            self.events = get_gamepad()
        except Exception as e:
            print(e)

    def get_events(self):
        return [
            event.code
            for event in self.events
            if event.code
            in [
                "SYN_REPORT",
                "MSC_SCAN",
                "BTN_SOUTH",
                "BTN_EAST",
                "BTN_WEST",
                "BTN_NORTH",
            ]
        ]

    def convert_events_to_actions(self):
        events = self.get_events()
        if events[0] in ["SYN_REPORT", "MSC_SCAN"]:
            return None

        return {"action": ACTION_MAP.get(*events)}

    def run(self):
        while True:
            self.update()
            actions = self.convert_events_to_actions()
            if actions is not None:
                return actions
