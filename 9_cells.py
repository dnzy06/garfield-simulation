import math
import ctypes
import ROOT
import Garfield

gas = ROOT.Garfield.MediumMagboltz()
gas.LoadGasFile('../garfield/Examples/DriftTube/ar_93_co2_7_3bar.gas')


gas.LoadIonMobility('IonMobility_He+_He.txt')

cmp = ROOT.Garfield.ComponentAnalyticField()
cmp.SetMedium(gas)

# Wire diameters [cm].
ds = 0.0020 # sense wires
dc = 0.0080 # field wires

# Voltage settings.
vs = 2000. # sense wires
vc = 0.

# Define drift cell size (cm)
cellSize = 1.8

# Add the sense (anode) wires.
# cmp.AddWire(0, 0, ds, vs, 's')
# cmp.AddWire(0, cellSize, ds, vs)
# cmp.AddWire(0, -cellSize, ds, vs)
# cmp.AddWire(cellSize, 0, ds, vs)
# cmp.AddWire(-cellSize, 0, ds, vs)
# cmp.AddWire(-cellSize, cellSize, ds, vs)
# cmp.AddWire(-cellSize, -cellSize, ds, vs)
# cmp.AddWire(cellSize, cellSize, ds, vs)
# cmp.AddWire(cellSize, -cellSize, ds, vs)
# 
# # Add the cathode wires.
# cmp.AddWire(0, cellSize * 0.5, dc, vc)
# cmp.AddWire(0, -cellSize * 0.5, dc, vc)
# cmp.AddWire(-cellSize * 0.5, cellSize * 0.5, dc, vc)
# cmp.AddWire(cellSize * 0.5, cellSize * 0.5, dc, vc)
# cmp.AddWire(-cellSize * 0.5, 0, dc, vc)
# cmp.AddWire(cellSize * 0.5, 0, dc, vc)
# cmp.AddWire(-cellSize * 0.5, -cellSize * 0.5, dc, vc)
# cmp.AddWire(cellSize * 0.5, -cellSize * 0.5, dc, vc)
# 
# cmp.AddWire(-cellSize * 0.5, cellSize, dc, vc)
# cmp.AddWire(-cellSize * 0.5, cellSize, dc, vc)
# cmp.AddWire(-cellSize * 0.5, cellSize * 1.5, dc, vc)
# cmp.AddWire(cellSize * 0.5, cellSize, dc, vc)
# cmp.AddWire(cellSize * 0.5, cellSize * 1.5, dc, vc)
# cmp.AddWire(0, cellSize * 1.5, dc, vc)

sense_wire_coords = set()
for i in range(-1,2):
    for j in range(-1,2):
        x = i * cellSize
        y = j * cellSize
        cmp.AddWire(x, y, ds, vs, 's')
        sense_wire_coords.add((x,y))

for i in [-1.5, -1, -0.5, 0, 0.5, 1, 1.5]:
    for j in [-1.5, -1, -0.5, 0, 0.5, 1, 1.5]:
        x = i * cellSize
        y = j * cellSize
        if ((x,y) not in sense_wire_coords):
            cmp.AddWire(x, y, dc, vc)

# Add planes
cmp.AddPlaneY(-2.9, 0)
cmp.AddPlaneY(2.9, 0)
cmp.AddPlaneX(-2.9, 0)
cmp.AddPlaneX(2.9, 0)

# Plot isopotential contours.
fieldView = ROOT.Garfield.ViewField(cmp)
xmin = -cellSize * 1.5 - 0.1
xmax =  cellSize * 1.5 + 0.1
ymin = -cellSize * 1.5 - 0.1
ymax = cellSize * 1.5 + 0.1
fieldView.SetArea(xmin, ymin, xmax, ymax)
fieldView.SetVoltageRange(-2000., 3000.)
fieldView.SetNumberOfContours(40)
fieldView.Plot("v", "CONT1")

# Plot field lines.
xf = ROOT.std.vector('double')()
yf = ROOT.std.vector('double')()
zf = ROOT.std.vector('double')()
fieldView.EqualFluxIntervals(xmin, ymax, 0, xmax, ymax, 0, xf, yf, zf, 20)
fieldView.PlotFieldLines(xf, yf, zf, True, False)

# Plot field lines from the bottom half of the plot.
xf_bottom = ROOT.std.vector('double')()
yf_bottom = ROOT.std.vector('double')()
zf_bottom = ROOT.std.vector('double')()
# Start at the bottom edge of the plotting area (ymin)
fieldView.EqualFluxIntervals(xmin, ymin, 0, xmax, ymin, 0, xf_bottom, yf_bottom, zf_bottom, 20)
fieldView.PlotFieldLines(xf_bottom, yf_bottom, zf_bottom, True, False)

# Plot field lines from the left side of the plot.
xf_left = ROOT.std.vector('double')()
yf_left = ROOT.std.vector('double')()
zf_left = ROOT.std.vector('double')()
# Start at the left edge of the plotting area (xmin)
fieldView.EqualFluxIntervals(xmin, ymin, 0, xmin, ymax, 0, xf_left, yf_left, zf_left, 20)
fieldView.PlotFieldLines(xf_left, yf_left, zf_left, True, False)

# Plot field lines from the right side of the plot.
xf_right = ROOT.std.vector('double')()
yf_right = ROOT.std.vector('double')()
zf_right = ROOT.std.vector('double')()
# Start at the right edge of the plotting area (xmax)
fieldView.EqualFluxIntervals(xmax, ymin, 0, xmax, ymax, 0, xf_right, yf_right, zf_right, 20)
fieldView.PlotFieldLines(xf_right, yf_right, zf_right, True, False)


xmin = -0.9
xmax = 0.9
ymin = -0.9
ymax = 0.9
# Plot field lines.
xf = ROOT.std.vector('double')()
yf = ROOT.std.vector('double')()
zf = ROOT.std.vector('double')()
fieldView.EqualFluxIntervals(xmin, ymax, 0, xmax, ymax, 0, xf, yf, zf, 20)
fieldView.PlotFieldLines(xf, yf, zf, True, False)

# Plot field lines from the bottom half of the plot.
xf_bottom = ROOT.std.vector('double')()
yf_bottom = ROOT.std.vector('double')()
zf_bottom = ROOT.std.vector('double')()
# Start at the bottom edge of the plotting area (ymin)
fieldView.EqualFluxIntervals(xmin, ymin, 0, xmax, ymin, 0, xf_bottom, yf_bottom, zf_bottom, 20)
fieldView.PlotFieldLines(xf_bottom, yf_bottom, zf_bottom, True, False)

# Plot field lines from the left side of the plot.
xf_left = ROOT.std.vector('double')()
yf_left = ROOT.std.vector('double')()
zf_left = ROOT.std.vector('double')()
# Start at the left edge of the plotting area (xmin)
fieldView.EqualFluxIntervals(xmin, ymin, 0, xmin, ymax, 0, xf_left, yf_left, zf_left, 20)
fieldView.PlotFieldLines(xf_left, yf_left, zf_left, True, False)

# Plot field lines from the right side of the plot.
xf_right = ROOT.std.vector('double')()
yf_right = ROOT.std.vector('double')()
zf_right = ROOT.std.vector('double')()
# Start at the right edge of the plotting area (xmax)
fieldView.EqualFluxIntervals(xmax, ymin, 0, xmax, ymax, 0, xf_right, yf_right, zf_right, 20)
fieldView.PlotFieldLines(xf_right, yf_right, zf_right, True, False)

# Plot the cell layout.
cellView = ROOT.Garfield.ViewCell(cmp)
cellView.SetCanvas(fieldView.GetCanvas())
cellView.SetArea(xmin, ymin, xmax, ymax)
cellView.Plot2d()


input("Press enter to close program")

import os

def cleanup_and_exit():
    """
    This function explicitly closes all ROOT canvases and then forces a clean
    exit of the program to prevent a crash during Python's garbage collection
    phase when interacting with C++ libraries like ROOT.
    """
    # First, close any open ROOT canvases gracefully.
    for obj in ROOT.gROOT.GetListOfCanvases():
        obj.Close()

    # Wait for the user to acknowledge the simulation is complete.
    input("Simulation complete. Press Enter to exit the program...")

    # Now, force a clean exit. This is a common workaround for crashes that
    # occur during the Python interpreter's shutdown process with C++ bindings.
    os._exit(0)

cleanup_and_exit()
