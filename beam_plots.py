import os
import numpy as np
import matplotlib.pyplot as plt
import pandas

size = 20
plt.rc("font", size=size)
plt.rc("font", weight="normal")

material = "copper"#input("Which material? (silver/copper)\n")
if not os.path.exists("beams/"+material):
        os.makedirs("beams/"+material)
band = "WR10"#input("Which bandwidth? (e.g. WR10)\n")
if not os.path.exists("beams/"+material+"/"+band):
        os.makedirs("beams/"+material+"/"+band)
date = "2026_11_30"#input("Which day? (yyyy_mm_dd)\n")

#to link planes and axes:
#structure is "plane":[ax1, ax3]
#ax1 = xrot' (DUT), ax3 = xrot''
planes_to_axes = {"Dccw_co":["-45.0", "45.0"], "H_co":["0.0", "0.0"], "Dcw_co":["45.0", "-45.0"], "E_co":["90.0", "90.0"],
                  "Dccw_cross":["-45.0", "-45.0"], "H_cross":["0.0", "90.0"], "Dcw_cross":["45.0", "45.0"], "E_cross":["90.0", "0.0"]}

#function to find the right files of the plane scane, given the plane
def plane_files(folder, plane):
        ax1, ax3 = planes_to_axes[plane]
        all_files = np.array(list(np.char.split(os.listdir("./"+material+"/"+folder), "_"))[:-1])
        plane_ind1 = all_files[:, 4]==ax1
        plane_ind3 = all_files[plane_ind1][:, 8]==ax3
        return np.array(os.listdir("./"+material+"/"+folder)[:-1])[plane_ind1][plane_ind3]
                

#function to read files: each folder in "alignment" has a motor movement
def read_motor(folder, files):
        """
        input: a group of .csv files containing VNA data for each motor position
        outputs:
        - array with angles
        - array with S12 for the central frequency
        """
        pos = []
        S = []
        for file in files: #each file we want to read is .csv and has VNA data at different motor positions
                pos.append(float(file.split("_")[6])) #the position of ax2 in the file name is zrot
                #VNA data:
                S12 = pandas.read_csv("./"+material+"/"+folder+"/"+file, skiprows=6)["S12(DB)"]
                S.append(S12[len(S12)//2])
        return np.array(pos), np.array(S)

def plot(x, y, N_plots, date):
        """
        x and y have dimensions N_planes x N_points and have to be plotted in N_planes/2 (co and cross in one plot) plots with N_points each
        """
        titles = ["Dccw-plane", "H-plane", "Dcw-plane", "E-plane"]
        fig, axs = plt.subplots(1, N_plots, figsize=(40, 10), sharey=True)
        for i in range(N_plots):
                ax = axs[i]
                ax.plot(x[i, :], y[i, :], "og", label="co")
                ax.plot(x[i+4, :], y[i+4, :], "om", label="cross")
                ax.set_xlabel("angle [deg]")
                ax.set_ylabel("amplitude [dB]")
                ax.legend()
                ax.set_title(titles[i], size=40)
        fig.savefig("beams/"+material+"/"+band+"/"+"beam_"+material+"_"+date+".png")
        plt.close()
        return 0

folder = np.array(os.listdir("./"+material))[np.strings.startswith(os.listdir("./"+material), date)][0]
normalisation = max(read_motor(folder, plane_files(folder, "H_co"))[1])
N_planes = len(list(planes_to_axes.keys()))
N_points = len(os.listdir("./"+material+"/"+folder))//len(list(planes_to_axes.keys()))
p = np.zeros((N_planes, N_points))
s = np.zeros((N_planes, N_points))
for plane in list(planes_to_axes.keys()):
        index = np.array(list(planes_to_axes.keys()))==plane
        p[index, :], s[index, :] = read_motor(folder, plane_files(folder, plane))
plot(p, s-normalisation, N_planes//2, date)