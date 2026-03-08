print("SCRIPT STARTED")

from lightkurve import read
import matplotlib.pyplot as plt

# LOAD EXOPLANET FILE 
filename = "FILENAME HERE" # ADD THE EXOPLANET FILE NAME HERE
lc = read(filename)
print("Loaded FITS file")

# CLEAN UP THE PLOT
lc = lc.PDCSAP_FLUX.remove_nans().remove_outliers()

# FLATTEN THE LIGHT CURVE TO REMOVE STELLER VARIABILITY
# (Kepler-48b is ~4.78 d, so make flattening gentler to preserve shallow transits)
flat, trend = lc.flatten(window_length=601, return_trend=True)

# NORMALIZE
flat = flat.normalize()

print("Cleaned & flattened data")

# PLOT FLATTENED LIGHT CURVE 
flat.plot()
plt.show()
print("Plotted flattened light curve")

# PERIODOGRAM 
periodogram = flat.to_periodogram(
    method="bls",
    minimum_period= ,  #ADD MINIMUM VALUE -2 days TO THE KNOWN TRANSITION PERIOD
    maximum_period= ,  #ADD MAXIMUM VALUE +2 days TO THE KNOWN TRANSITION PERIOD
    duration=[0.08, 0.10, 0.12, 0.14, 0.16, 0.18, 0.20],  # transit duration trials (days)
    frequency_factor=15
)
periodogram.plot()
plt.show()
print("BLS Periodogram plotted")

# BEST PERIOD
best_period = periodogram.period_at_max_power
best_t0 = periodogram.transit_time_at_max_power
best_dur = periodogram.duration_at_max_power

print("Best period found:", best_period)
print("Best duration:", best_dur)

# FOLD THE LIGHT CURVE (use epoch_time so the dip aligns cleanly)
folded = flat.fold(best_period, epoch_time=best_t0)

# PLOT FOLDED TRANSIT (ZOOM X-AXIS)
ax = folded.plot()

# zoom around the transit; make this bigger/smaller as needed
ax.set_xlim(-1, 1)

plt.show()

print("Folded transit plotted")
print("SCRIPT FINISHED")
