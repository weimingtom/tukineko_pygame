"""Base command classes for NScripter."""


class BaseCommand:
    """Base class for all command types (SF, SFE, SE, VE, VFE, F, E, FE)."""

    def check_command(self, line: str, cmd: str) -> bool:
        if line == cmd:
            return True
        if len(line) > len(cmd) and line.startswith(cmd) and line[len(cmd)] in (' ', '\t'):
            return True
        return False

    def check(self, line: str) -> bool:
        return False

    def execute(self):
        pass

    def debug(self, msg: str):
        print(msg)


class SFCommand(BaseCommand):
    pass


class SFECommand(BaseCommand):
    pass


class SECommand(BaseCommand):
    pass


class VECommand(BaseCommand):
    pass


class VFECommand(BaseCommand):
    pass


class FCommand(BaseCommand):
    pass


class ECommand(BaseCommand):
    pass


class FECommand(BaseCommand):
    pass
