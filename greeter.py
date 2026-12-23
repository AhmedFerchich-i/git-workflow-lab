"""Greet people in several languages. Built for Git practice."""
import sys

__version__ = "1.0.12"

GREETINGS = {
    "en": "Hello",
    "fr": "Bonjour",
    "es": "Hola",
    "hu": "Szia",
    "nl": "Hallo",
    "fi": "Hei",
    "it": "Ciao",
    "da": "Hej",
    "pt": "Ola",
    "ga": "Dia duit",
    "ro": "Salut",
    "hi": "Namaste",
    "id": "Halo",
    "de": "Hallo",
    "ja": "Konnichiwa",
    "sw": "Habari",
    "cs": "Ahoj",
    "tr": "Merhaba",
    "pl": "Czesc",
    "haw": "Aloha",
    "sv": "Hej",
    "ar": "Marhaba",
    "zu": "Sawubona",
}


def greet(name="World", lang="en", shout=False, quiet=False):
    word = GREETINGS.get(lang, GREETINGS["en"])
    message = f"{word}, {name}!"
    if shout:
        return message.upper()
    if quiet:
        return message.lower()
    return message


def main(argv):
    lang = "en"
    shout = False
    quiet = False
    names = []
    if "--version" in argv:
        print(__version__)
        return
    for arg in argv:
        if arg.startswith("--lang="):
            lang = arg.split("=", 1)[1]
        elif arg == "--shout":
            shout = True
        elif arg == "--quiet":
            quiet = True
        else:
            names.append(arg)
    print(greet(names[0] if names else "World", lang=lang, shout=shout, quiet=quiet))


if __name__ == "__main__":
    main(sys.argv[1:])
