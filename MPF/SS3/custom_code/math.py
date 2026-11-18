from mpf.core.custom_code import CustomCode

class Math(CustomCode):
    def bitwiseOr(self, player_variable, value):
        return self.machine.game.player[player_variable] | value
