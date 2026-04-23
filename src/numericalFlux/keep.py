import numpy as np

from physics.conversions import convertConservativeToPrimitive

def computeKEEPFlux(leftState, rightState, direction, gamma):
    rho_L, u_L, v_L, p_L = convertConservativeToPrimitive(leftState, gamma)
    rho_R, u_R, v_R, p_R = convertConservativeToPrimitive(rightState, gamma)

    rhoBar = 0.5 * (rho_L + rho_R)
    uBar = 0.5 * (u_L + u_R)
    vBar = 0.5 * (v_L + v_R)
    pBar = 0.5 * (p_L + p_R)
    
    uiui = (u_R * u_L) + (v_R * v_L)
    
    if direction == 'x':
        C = rhoBar * uBar
        Mx = (rhoBar * uBar * uBar) + pBar
        My = rhoBar * uBar * vBar
        K = rhoBar * uBar * (0.5 * uiui)
        I = rhoBar * uBar * (((p_L / rho_L) + (p_R / rho_R)) / (2 * (gamma - 1)))
        P = 0.5 * ((u_R * p_L) + (u_L * p_R))
    if direction == 'y':
        C = rhoBar * vBar
        Mx = rhoBar * uBar * vBar
        My = (rhoBar * vBar * vBar) + pBar
        K = rhoBar * vBar * (0.5 * uiui)
        I = rhoBar * vBar * (((p_L / rho_L) + (p_R / rho_R)) / (2 * (gamma - 1)))
        P = 0.5 * ((v_R * p_L) + (v_L * p_R))

    flux = np.array([
        C,
        Mx,
        My,
        K + I + P
    ])
    
    return flux