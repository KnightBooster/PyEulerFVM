import h5py
import matplotlib.pyplot as plt

fig, ax = plt.subplots(nrows=1, ncols=2, figsize=(15, 6), squeeze=False)

machLabel = 'Mach0_4'
machNumber = 0.4

dataFiles = [
    # f'./data/TGVortex/{machLabel}/Rusanov/FirstOrder/SSPRK3/CFL0.3/64x64cells/solution.h5',
    # f'./data/TGVortex/{machLabel}/Rusanov/FirstOrder/SSPRK3/CFL0.3/128x128cells/solution.h5',
    # f'./data/TGVortex/{machLabel}/Rusanov/MUSCL_vanAlbada/SSPRK3/CFL0.3/64x64cells/solution.h5',
    # f'./data/TGVortex/{machLabel}/Rusanov/MUSCL_vanAlbada/SSPRK3/CFL0.3/128x128cells/solution.h5',
    
    # f'./data/TGVortex/{machLabel}/KEP/FirstOrder/SSPRK3/CFL0.3/64x64cells/solution.h5',
    # f'./data/TGVortex/{machLabel}/KEP/FirstOrder/SSPRK3/CFL0.3/128x128cells/solution.h5',
    
    f'./data/TGVortex/{machLabel}/KEEP/FirstOrder/SSPRK3/CFL0.3/64x64cells/solution.h5',
    f'./data/TGVortex/{machLabel}/KEEP/FirstOrder/SSPRK3/CFL0.3/128x128cells/solution.h5',
    
    f'./data/TGVortex/{machLabel}/KEEP/FourthOrder_None/SSPRK3/CFL0.3/64x64cells/solution.h5',
    f'./data/TGVortex/{machLabel}/KEEP/FourthOrder_None/SSPRK3/CFL0.3/128x128cells/solution.h5'
]

labels = [
    # 'Rusanov, First Order (64x64 cells)',
    # 'Rusanov, First Order (128x128 cells)',
    # 'Rusanov, MUSCL with van Albada limiting (64x64 cells)',
    # 'Rusanov, MUSCL with van Albada limiting (128x128 cells)',
    
    # 'KEP, First Order (64x64 cells)',
    # 'KEP, First Order (128x128 cells)',
    
    'KEEP, First Order (64x64 cells)',
    'KEEP, First Order (128x128 cells)',
    
    'KEEP, Fourth Order with no limiting (64x64 cells)',
    'KEEP, Fourth Order with no limiting (128x128 cells)'
]

# dataFiles = ['./data/TGVortex/Mach0_05/KEEP/FirstOrder/SSPRK3/CFL0.3/64x64cells/solution.h5',
#              './data/TGVortex/Mach0_05/KEEP/MUSCL_vanLeer/SSPRK3/CFL0.3/64x64cells/solution.h5',
#             './data/TGVortex/Mach0_05/KEEP/MUSCL_noLimiting/SSPRK3/CFL0.3/64x64cells/solution.h5',
#             './data/TGVortex/Mach0_05/KEEP/MUSCL_vanAlbada/SSPRK3/CFL0.3/64x64cells/solution.h5',
#             './data/TGVortex/Mach0_05/KEEP/FourthOrder/SSPRK3/CFL0.3/64x64cells/solution.h5'
# ]

# labels = [
#     'KEEP, First Order',
#     'KEEP, MUSCL with van Leer limiting',
#     'KEEP, MUSCL with no limiting',
#     'KEEP, MUSCL with van Albada limiting',
#     'KEEP, Fourth Order'
# ]

# kepFiles0_05 = [
#     './data/TGVortex/Mach0_05/KEP/FirstOrder/SSPRK3/CFL0.3/64x64cells/solution.h5',
#     './data/TGVortex/Mach0_05/KEP/FirstOrder/SSPRK3/CFL0.3/128x128cells/solution.h5',
#     './data/TGVortex/Mach0_05/KEP/MUSCL_vanAlbada/SSPRK3/CFL0.3/64x64cells/solution.h5',
#     './data/TGVortex/Mach0_05/KEP/MUSCL_vanAlbada/SSPRK3/CFL0.3/128x128cells/solution.h5'
# ]

# kepFiles0_05_labels = [
#     'KEP, First Order (64x64 cells)',
#     'KEP, First Order (128x128 cells)',
#     'KEP, MUSCL van Albada (64x64 cells)',
#     'KEP, MUSCL van Albada (128x128 cells)'
# ]

# keepFiles_M0_05 = [
#     './data/TGVortex/Mach0_05/KEEP/FirstOrder/SSPRK3/CFL0.3/64x64cells/solution.h5',
#     './data/TGVortex/Mach0_05/KEEP/MUSCL_vanLeer/SSPRK3/CFL0.3/64x64cells/solution.h5',
#     './data/TGVortex/Mach0_05/KEEP/MUSCL_noLimiting/SSPRK3/CFL0.3/64x64cells/solution.h5',
#     './data/TGVortex/Mach0_05/KEEP/MUSCL_vanAlbada/SSPRK3/CFL0.3/64x64cells/solution.h5'
# ]

# keepFiles_M0_05_labels = [
#     'KEEP, First Order',
#     'KEEP, MUSCL with van Leer limiting',
#     'KEEP, MUSCL with no limiting',
#     'KEEP, MUSCL with van Albada limiting'
# ]

for dataFile in dataFiles:
    file = h5py.File(dataFile, 'r')

    solution = file['solution']
    time = file['time']

    deltaX, deltaY = solution.attrs['cellWidth']

    rho = solution[:, 0, :, :]
    u = solution[:, 1, :, :] / rho
    v = solution[:, 2, :, :] / rho
    rho_E = solution[:, 3, :, :]

    ke = 0.5 * (u**2 + v**2)
    p = (rho_E - ke) * (solution.attrs['gamma'] - 1)
    rho_s = rho * (p / (rho**solution.attrs['gamma']))    
    
    totalKE = ke.sum(axis=(1, 2)) * deltaX * deltaY
    totalKE /= totalKE[0]
    
    total_rho_s = rho_s.sum(axis=(1, 2)) * deltaX * deltaY
    total_rho_s /= total_rho_s[0]

    delta_total_rho_s = total_rho_s[1: ] - total_rho_s[:-1]
    
    timeValuesND = time[:, 1] * machNumber

    ax[0, 0].plot(timeValuesND, totalKE)
    ax[0, 1].plot(timeValuesND[1:], delta_total_rho_s)

# plt.savefig('./data/TGVortex/KEP/MUSCL_vanLeer/SSPRK3/CFL0.3/32x32cells/kinetic_energy.png')

ax[0, 0].set_title('Normalized Total Kinetic Energy vs Time', fontsize=20)
ax[0, 0].set_xlabel('Nondimensional Time', fontsize=14)
ax[0, 0].set_ylabel('Normalized Total Kinetic Energy', fontsize=14)
ax[0, 0].grid()
# ax[0, 0].set_ylim(0, 2)
ax[0, 0].legend(labels)

ax[0, 1].set_title('Normalized Total Entropy Change vs Time', fontsize=20)
ax[0, 1].set_xlabel('Nondimensional Time', fontsize=14)
ax[0, 1].set_ylabel('Normalized Total Entropy Change', fontsize=14)
ax[0, 1].grid()
ax[0, 1].legend(labels)

plt.tight_layout()
print(f'Saving plot to ./plots/TGVortex/{machLabel}/firstvfourth.png with dpi=600')
plt.savefig(f'./plots/TGVortex/{machLabel}/firstvfourth.png', dpi=600)
plt.show()


