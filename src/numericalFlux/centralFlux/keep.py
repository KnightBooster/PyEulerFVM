import numpy as np

from physics.conversions import convertConservativeToPrimitive

def computeKEEPFlux(solution, direction, ghostCellCount, gamma):
    ng = ghostCellCount
    primitive = convertConservativeToPrimitive(solution, gamma)

    if direction == 'x':
        V_i = primitive[:, :-1, ng:-ng]
        V_ip1 = primitive[:, 1:, ng:-ng]
    else:
        V_i = primitive[:, ng:-ng, :-1]
        V_ip1 = primitive[:, ng:-ng, 1:]

    rho_i, u_i, v_i, p_i = V_i
    rho_ip1, u_ip1, v_ip1, p_ip1 = V_ip1
    
    rhoBar = 0.5 * (rho_i + rho_ip1)
    uBar = 0.5 * (u_i + u_ip1)
    vBar = 0.5 * (v_i + v_ip1)
    pBar = 0.5 * (p_i + p_ip1)
    
    uiui = (u_ip1 * u_i) + (v_ip1 * v_i)

    if direction == 'x':
        C = rhoBar * uBar
        Mx = (rhoBar * uBar * uBar) + pBar
        My = rhoBar * uBar * vBar
        K = rhoBar * uBar * (0.5 * uiui)
        I = rhoBar * uBar * (((p_i / rho_i) + (p_ip1 / rho_ip1)) / (2 * (gamma - 1)))
        P = 0.5 * ((u_ip1 * p_i) + (u_i * p_ip1))
    if direction == 'y':
        C = rhoBar * vBar
        Mx = rhoBar * uBar * vBar
        My = (rhoBar * vBar * vBar) + pBar
        K = rhoBar * vBar * (0.5 * uiui)
        I = rhoBar * vBar * (((p_i / rho_i) + (p_ip1 / rho_ip1)) / (2 * (gamma - 1)))
        P = 0.5 * ((v_ip1 * p_i) + (v_i * p_ip1))

    flux = np.zeros_like(V_i)
    flux[0] = C
    flux[1] = Mx
    flux[2] = My
    flux[3] = K + I + P
    
    return flux