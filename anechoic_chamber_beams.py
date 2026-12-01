from anechoic_chamber import AnechoicChamber
import numpy as np

ac = AnechoicChamber(75, 110, 1, 100, "point", 5) #start_freq [GHz], stop_freq [GHz], freq_resolution [GHz], IF_bandwidth [Hz], average_mode, average_count

#motors:
#1-> x_rot' (DUT)
#2-> z_rot
#3-> x_rot''
#4-> x
#5-> y
#6-> z_lin

Dccw_co = ac.generate_positions(-45, [-90, 90, 1], 45, 0, 0, 0)
H_co = ac.generate_positions(0, [-90, 90, 1], 0, 0, 0, 0)
Dcw_co = ac.generate_positions(45, [-90, 90, 1], -45, 0, 0, 0)
E_co = ac.generate_positions(90, [-90, 90, 1], 90, 0, 0, 0)

Dccw_cross = ac.generate_positions(-45, [-90, 90, 1], -45, 0, 0, 0)
H_cross = ac.generate_positions(0, [-90, 90, 1], 90, 0, 0, 0)
Dcw_cross = ac.generate_positions(45, [-90, 90, 1], 45, 0, 0, 0)
E_cross = ac.generate_positions(90, [-90, 90, 1], 0, 0, 0, 0)

pos = np.concatenate([Dccw_co, H_co, Dcw_co, E_co, Dccw_cross, H_cross, Dcw_cross, E_cross])
ac.scan("WR10/LiteBIRD/copper1", "copper1_beams_WR10", pos)