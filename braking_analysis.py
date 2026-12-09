import os
import fastf1
from fastf1 import plotting
import matplotlib.pyplot as plt

# 1. Turn on local cache so race data downloads only once
os.makedirs('cache', exist_ok=True)
fastf1.Cache.enable_cache('cache')

# 2. Apply FastF1 dark theme styling
plotting.setup_mpl(misc_mpl_mods=False, color_scheme='fastf1')

# 3. Load 2025 British Grand Prix Qualifying session
session = fastf1.get_session(2025, 'Silverstone', 'Q')
session.load(telemetry=True, laps=True, weather=False)

# 4. Grab the fastest qualifying lap for Norris vs. Verstappen
lap_d1 = session.laps.pick_drivers('NOR').pick_fastest()
lap_d2 = session.laps.pick_drivers('VER').pick_fastest()

# Extract car sensor telemetry and add track distance (in meters)
tel_d1 = lap_d1.get_car_data().add_distance()
tel_d2 = lap_d2.get_car_data().add_distance()

# Get official team colors
color_d1 = plotting.get_team_color(lap_d1['Team'], session=session)
color_d2 = plotting.get_team_color(lap_d2['Team'], session=session)

# 5. Build a 4-panel telemetry chart
fig, ax = plt.subplots(4, 1, figsize=(12, 10), sharex=True,
                       gridspec_kw={'height_ratios': [3, 1, 1, 1]})

# Panel 1: Speed (km/h)
ax[0].plot(tel_d1['Distance'], tel_d1['Speed'], color=color_d1, label=f"NOR ({lap_d1['LapTime']})")
ax[0].plot(tel_d2['Distance'], tel_d2['Speed'], color=color_d2, label=f"VER ({lap_d2['LapTime']})")
ax[0].set_ylabel('Speed (km/h)')
ax[0].set_title('2025 British GP Qualifying: Fastest Lap Telemetry Comparison')
ax[0].legend(loc='lower right')
ax[0].grid(True, alpha=0.3)

# Panel 2: Throttle (%)
ax[1].plot(tel_d1['Distance'], tel_d1['Throttle'], color=color_d1)
ax[1].plot(tel_d2['Distance'], tel_d2['Throttle'], color=color_d2)
ax[1].set_ylabel('Throttle (%)')
ax[1].grid(True, alpha=0.3)

# Panel 3: Brake (On/Off)
ax[2].plot(tel_d1['Distance'], tel_d1['Brake'], color=color_d1)
ax[2].plot(tel_d2['Distance'], tel_d2['Brake'], color=color_d2)
ax[2].set_ylabel('Brake')
ax[2].grid(True, alpha=0.3)

# Panel 4: Gear
ax[3].plot(tel_d1['Distance'], tel_d1['nGear'], color=color_d1)
ax[3].plot(tel_d2['Distance'], tel_d2['nGear'], color=color_d2)
ax[3].set_ylabel('Gear')
ax[3].set_xlabel('Track Distance (m)')
ax[3].grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('silverstone_telemetry_comparison.png', dpi=300)
plt.show()