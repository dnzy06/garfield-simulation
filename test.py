import ROOT
import Garfield
import ctypes

# To ensure the windows are displayed on XQuartz, do NOT set batch mode.
# The default is graphical mode, which is what we want.
# ROOT.gROOT.SetBatch(True) # DO NOT UNCOMMENT THIS LINE

# Create an analytic component for simple geometries.
# We will not be using a field map, just the analytic functions.
cmp = ROOT.Garfield.ComponentAnalyticField()

# Define the dimensions and properties of the wire.
wire_x = 0.0    # x-coordinate of the wire's center
wire_y = 0.0    # y-coordinate of the wire's center
wire_diameter = 0.002 # Diameter in cm (e.g., 20 microns)
wire_voltage = -1000.0  # Voltage of the wire in Volts

# Add the wire to the component.
# The AddWire parameters are: x, y, diameter, voltage, label
# The length, tension, rho, and ntrap are optional and use default values.
cmp.AddWire(wire_x, wire_y, wire_diameter, wire_voltage, "MyWire")

# Print the geometry to verify it was added correctly.`

# Add a plane at a certain distance to see a field.
# The voltage difference between the wire and a grounded plane creates the field.
cmp.AddPlaneY(-0.5, 0.0) # Add a ground plane at y = -0.5 cm
cmp.AddPlaneY(0.5, 0.0)  # Add another ground plane at y = 0.5 cm

# Create a viewer to plot the electric field.
view_field = ROOT.Garfield.ViewField()
view_field.SetComponent(cmp)

# Set up the canvas for plotting.
canvas = ROOT.TCanvas("canvas", "", 600, 600)
view_field.SetCanvas(canvas)

# Define the area to plot.
view_field.SetArea(-0.1, -0.6, 0.1, 0.6)

# Plot the field lines.
view_field.Plot(True)
canvas.Update()

print("The plot with the wire and field lines has been created.")

# The script is now waiting for you to press Enter in the terminal.
# The window will remain open on your XQuartz display.
# To close the figure and exit the program, please press Enter.
input("Press Enter to close the plot and exit the program...")

