from roux.lse import RouxLSE
from solver.cube_data import CubeData

test_lse = RouxLSE(CubeData.cube)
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