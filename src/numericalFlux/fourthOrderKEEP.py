import numpy as np

from physics.conversions import convertConservativeToPrimitive

def computeFourthOrderKEEPFlux(solution, direction, ghostCellCount, gamma):
    ng = ghostCellCount
    primitive = convertConservativeToPrimitive(solution, gamma)

    if direction == 'x':
        V_im1 = primitive[:, :-3, ng:-ng]
        V_i   = primitive[:, 1:-2, ng:-ng]
        V_ip1 = primitive[:, 2:-1, ng:-ng]
        V_ip2 = primitive[:, 3:, ng:-ng]
    else:
        V_im1 = primitive[:, ng:-ng, :-3]
        V_i   = primitive[:, ng:-ng, 1:-2]
        V_ip1 = primitive[:, ng:-ng, 2:-1]
        V_ip2 = primitive[:, ng:-ng, 3:]

    rho_im1, u_im1, v_im1, p_im1 = V_im1
    rho_i,   u_i,   v_i,   p_i   = V_i
    rho_ip1, u_ip1, v_ip1, p_ip1 = V_ip1
    rho_ip2, u_ip2, v_ip2, p_ip2 = V_ip2

    # 4th-order face values
    rhoBar = (-1/16)*rho_im1 + (9/16)*rho_i + (9/16)*rho_ip1 - (1/16)*rho_ip2
    uBar   = (-1/16)*u_im1   + (9/16)*u_i   + (9/16)*u_ip1   - (1/16)*u_ip2
    vBar   = (-1/16)*v_im1   + (9/16)*v_i   + (9/16)*v_ip1   - (1/16)*v_ip2
    pBar   = (-1/16)*p_im1   + (9/16)*p_i   + (9/16)*p_ip1   - (1/16)*p_ip2
    
    uiui = (u_ip1 * u_i) + (v_ip1 * v_i)
    
    strict_uBar = 0.5 * (u_i + u_ip1)
    strict_vBar = 0.5 * (v_i + v_ip1)
    
    if direction == 'x':
        C = rhoBar * uBar
        Mx = (rhoBar * uBar * strict_uBar) + pBar
        My = rhoBar * vBar * strict_uBar
        K = rhoBar * uBar * (0.5 * uiui)
        I = rhoBar * uBar * (((p_i / rho_i) + (p_ip1 / rho_ip1)) / (2 * (gamma - 1)))
        P = 0.5 * ((u_ip1 * p_i) + (u_i * p_ip1))
    if direction == 'y':
        C = rhoBar * vBar
        Mx = rhoBar * uBar * strict_vBar
        My = (rhoBar * vBar * strict_vBar) + pBar
        K = rhoBar * vBar * (0.5 * uiui)
        I = rhoBar * vBar * (((p_i / rho_i) + (p_ip1 / rho_ip1)) / (2 * (gamma - 1)))
        P = 0.5 * ((v_ip1 * p_i) + (v_i * p_ip1))

    flux = np.zeros_like(V_i)
    flux[0] = C
    flux[1] = Mx
    flux[2] = My
    flux[3] = K + I + P
    
    return flux