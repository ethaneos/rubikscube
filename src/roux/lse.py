from solver.base_solver import BaseSolver
from solver.cube_data import CubeData

class RouxLSE(BaseSolver):
    def __init__(self, cube_array):
        super().__init__(cube_array)
        self.available_moves = ("M", "M'", "M2", "U2")
        self.create_check_combination([self.cube_data.U_CYCLES, self.cube_data.R_CYCLES, self.cube_data.D_CYCLES, self.cube_data.L_CYCLES, self.cube_data.F_CYCLES, self.cube_data.B_CYCLES])

if __name__ == "__main__":
    test_lse = RouxLSE()
    print(str(test_lse))
    test_lse.apply_cycles(test_lse.cube_data.U_CYCLES)
    test_lse.apply_cycles(test_lse.cube_data.U_CYCLES)
    test_lse.apply_cycles(test_lse.cube_data.M_CYCLES)
    test_lse.apply_cycles(test_lse.cube_data.M_CYCLES)
    test_lse.apply_cycles(test_lse.cube_data.U_CYCLES)
    test_lse.apply_cycles(test_lse.cube_data.U_CYCLES)
    test_lse.apply_cycles(test_lse.cube_data.M_CYCLES)
    test_lse.apply_cycles(test_lse.cube_data.M_CYCLES)
    print(str(test_lse))
    print(test_lse.check_combinations)
    test_lse.save_state()
    print(test_lse.find_move_solns(2,10, "M", "M'", "M2", "U2"))