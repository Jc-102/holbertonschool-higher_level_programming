#!/usr/bin/env python3
"""Generate personalized invitation files from a template."""


def generate_invitations(template, attendees):
    """Create output_X.txt files from a template and a list of attendees."""
    if not isinstance(template, str):
        print("Invalid input: template should be a string, got {}."
              .format(type(template).__name__))
        return
    if not isinstance(attendees, list) or \
            not all(isinstance(a, dict) for a in attendees):
        print("Invalid input: attendees should be a list of dictionaries, "
              "got {}.".format(type(attendees).__name__))
        return

    if not template.strip():
        print("Template is empty, no output files generated.")
        return
    if not attendees:
        print("No data provided, no output files generated.")
        return

    placeholders = ["name", "event_title", "event_date", "event_location"]

    for index, attendee in enumerate(attendees, start=1):
        content = template
        for key in placeholders:
            value = attendee.get(key)
            if value is None:
                value = "N/A"
            content = content.replace("{" + key + "}", str(value))

        filename = "output_{}.txt".format(index)
        try:
            with open(filename, "w") as file:
                file.write(content)
        except OSError as e:
            print("Error writing {}: {}".format(filename, e))