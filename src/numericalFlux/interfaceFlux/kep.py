import numpy as np
from physics.conversions import convertConservativeToPrimitive

def computeRiemannKEPFlux(leftState, rightState, direction, gamma):
    rho_L, u_L, v_L, p_L = convertConservativeToPrimitive(leftState, gamma)
    rho_R, u_R, v_R, p_R = convertConservativeToPrimitive(rightState, gamma)

    e_L = leftState[-1] / rho_L
    e_R = rightState[-1] / rho_R
    
    HL = e_L + (p_L / rho_L)
    HR = e_R + (p_R / rho_R)
    
    # Arithmetic averages based on Jameson's KEP scheme
    rhoBar = 0.5 * (rho_L + rho_R)
    uBar = 0.5 * (u_L + u_R)
    vBar = 0.5 * (v_L + v_R)
    HBar = 0.5 * (HL + HR)
    pBar = 0.5 * (p_L + p_R)
    
    if direction == 'x':
        flux = np.array([
            rhoBar * uBar,
            (rhoBar * uBar**2) + pBar,
            rhoBar * uBar * vBar,
            rhoBar * uBar * HBar
        ])
    elif direction == 'y':
        flux = np.array([
            rhoBar * vBar,
            rhoBar * uBar * vBar,
            (rhoBar * vBar**2) + pBar,
            rhoBar * vBar * HBar
        ])
    
    return flux