import ROOT
import Garfield

temperature = 293.15
pressure = 76

gas = ROOT.Garfield.MediumMagboltz("He", 90, "iC4H10", 10)
gas.SetTemperature(temperature)
gas.SetPressure(pressure)

nE = 20
emin = 100.
emax = 100000.
useLog = True

gas.SetFieldGrid(emin, emax, nE, useLog)
ncoll = 10

gas.GenerateGasTable(ncoll)
gas.WriteGasFile("he_90_ic4h10_10.gas")
